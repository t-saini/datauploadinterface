import logging
import time
from collections import deque
from pathlib import Path

DB_ONE_EXTENSIONS = [".csv", ".tsv", ".xlsx"]
DB_ONE_STEPS = [
    "Step 1/6: reading counts matrix into dataframe",
    "Step 2/6: validating required fields (gene_id, sample columns)",
    "Step 3/6: coercing types and handling missing values",
    "Step 4/6: normalizing counts (library-size / TPM-style placeholder)",
    "Step 5/6: generating QC summary (zero-count genes, depth distribution)",
    "Step 6/6: writing to database tables: genes, samples, counts, qc"]

DB_TWO_EXTENSIONS = [".vcf", ".vcf.gz"]
DB_TWO_STEPS = [
    "Step 1/7: scanning VCF header (FORMAT/INFO/sample IDs)",
    "Step 2/7: validating contigs and reference build (simulated)",
    "Step 3/7: parsing variant records (CHROM, POS, REF, ALT)",
    "Step 4/7: normalizing variants (left-align, split multiallelic)",
    "Step 5/7: annotating variants (VEP/ANN-style placeholder)",
    "Step 6/7: loading to database tables: variants, genotypes, annotations",
    "Step 7/7: building indexes (sample_id, gene_symbol, chrom_pos)",]

DB_THREE_EXTENSIONS = [".mzml", ".mzxml", ".csv", ".tsv"]
DB_THREE_STEPS = [
    "Step 1/7: registering raw run metadata (instrument, run_id)",
    "Step 2/7: extracting MS1/MS2 scan summaries (placeholder)",
    "Step 3/7: generating spectral QC (TIC, MS2 count, charge state)",
    "Step 4/7: linking to search pipeline outputs (simulated)",
    "Step 5/7: writing run registry + qc to database tables",
    "Step 6/7: storing file lineage/provenance metadata",
    "Step 7/7: finalizing and indexing by run_id",]

ACTION_SEQUENCE = {'Database 1':[DB_ONE_EXTENSIONS, DB_ONE_STEPS], 
                   'Database 2':[DB_TWO_EXTENSIONS, DB_TWO_STEPS],
                   'Database 3':[DB_THREE_EXTENSIONS, DB_THREE_STEPS]}

def upload_action(filename:str, location:str, log_buffer:deque, 
                           actions = ACTION_SEQUENCE) -> None:
    upload_set = actions[location]
    approved_extensions = upload_set[0]
    fictious_steps = upload_set[1]
    file_ext = str(Path(filename).suffix).lower()
    if file_ext not in approved_extensions:
        log_buffer.append(f"Submited file ends in {file_ext} only {', '.join(approved_extensions)} are allowed.")
        return 0
    logging.info(f"Contents from {filename} will be uploaded to {location}")
    time.sleep(0.8)
    for message in fictious_steps:
        logging.info(message)
        time.sleep(0.8)
    logging.info("Job Complete.")
