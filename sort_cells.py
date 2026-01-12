import argparse
import os
import numpy as np
import pandas as pd
import scanpy as sc
import scipy.io
import gzip

parser = argparse.ArgumentParser()

parser.add_argument('--loc', type=str, default='/data/Persist/samples/sample1',
                    help='Full path to the samples folder (/data/Persist/samples/sample1)')
parser.add_argument('--ids', type=str, default='/data/Persist/samples/ids.csv',
                    help='Full path to the input.csv (/data/Persist/samples/ids.csv)')

args = parser.parse_args()

if os.path.isfile(args.ids) == False:
    print("Error: input.csv (default) does not exist")
    print("# For usage type: python3.9 Error_error.py --help")
    exit()

# load IDs
ids_file = pd.read_csv(args.ids)

cell_ids = ids_file.iloc[:, 0]      # first column
well_ids = np.array(ids_file.iloc[:, -1])     # last column


adata = sc.read_10x_mtx(
    args.loc,                 # directory containing the 3 gz files
    var_names="gene_ids",
    make_unique=True
)

adata.obs["group"] = well_ids
groups = adata.obs["group"].unique()

for g in groups:
    sub = adata[adata.obs["group"] == g].copy()
    outdir = f"{g}"
    os.makedirs(outdir, exist_ok=True)

    # --- Write matrix.mtx.gz ---
    scipy.io.mmwrite(f"{outdir}/matrix.mtx", sub.X)
    with open(f"{outdir}/matrix.mtx", "rb") as f_in:
        with gzip.open(f"{outdir}/matrix.mtx.gz", "wb") as f_out:
            f_out.writelines(f_in)
    os.remove(f"{outdir}/matrix.mtx")

    # --- Write barcodes.tsv.gz ---
    with gzip.open(f"{outdir}/barcodes.tsv.gz", "wt") as f:
        for bc in sub.obs_names:
            f.write(f"{bc}\n")


    
