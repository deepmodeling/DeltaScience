# Study context

Nusinow et al. profiled 375 cancer cell lines by quantitative mass spectrometry using TMT 10-plex multiplexing. The study used 42 multiplexes. Each multiplex included nine cell-line samples and a common bridge mixture. The public author download used here is the pre-normalization protein-summed signal-to-noise table plus the sample-information workbook; neither file contains raw spectra.

The paper describes summing filtered peptide reporter signals to protein quantities, within-plex loading adjustment, log2 transformation, subtraction of each plex's bridge channel, and within-plex centering per protein. It states that missing values were not imputed. The input here begins at protein-level signal-to-noise, so the task starts after peptide filtering and feature summarization. It fixes median equalization as a reproducible adaptation because the paper does not specify the exact operator for its loading adjustment.

Primary study: Nusinow DP et al., “Quantitative Proteomics of the Cancer Cell Line Encyclopedia,” *Cell* 180 (2020), DOI 10.1016/j.cell.2019.12.023, PMID 31978347, PMCID PMC7339254. [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7339254/) · [Official author data page](https://gygi.hms.harvard.edu/publications/ccle.html) · [MassIVE accession MSV000085836](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?task=02cd1b6a7c674f3ebdbed300b5d9aa57).
