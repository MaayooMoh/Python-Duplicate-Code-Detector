# Dataset source and licensing

The project uses the **Python800 benchmark from IBM Research Project CodeNet**.

- [IBM Research announcement and documentation](https://research.ibm.com/blog/codenet-ai-neurips-2021)
- [Research paper: Puri et al., CodeNet (2021)](https://arxiv.org/abs/2105.12655)
- [Paper full text](https://arxiv.org/pdf/2105.12655)
- [Original IBM full archive](https://codait-cos-dax.s3.us.cloud-object-storage.appdomain.cloud/dax-project-codenet/1.0.0/Project_CodeNet.tar.gz)
- [Python800 download mirror used for this project](https://huggingface.co/datasets/qiankunmu/Project_CodeNet_Python800_and_Java250/resolve/main/Project_CodeNet_Python800.tar.gz)
- [Mirror dataset card](https://huggingface.co/datasets/qiankunmu/Project_CodeNet_Python800_and_Java250)

The standalone Python800 archive is a research mirror of the benchmark, not an IBM-hosted Python800 download. The collection itself was from programming judges (AIZU and AtCoder), not GitHub or Kaggle.

## Exact archive

File: `Project_CodeNet_Python800.tar.gz`  
Size: 30,641,525 bytes  
SHA-256: `39297d11df8030ce0b6619e678547a738d74c4715c5c9a5be0af83941a5587b0`

Download the exact archive into `data/raw/`. Do not extract it or execute the solutions. The notebook reads the archive directly and validates the frozen source fingerprints.

## License and public distribution

IBM's CodeNet dataset is under CDLA-Permissive 2.0. The full [license text](CDLA-Permissive-2.0.txt) and [original license PDF](CDLA-Permissive-2.0.pdf) are included. The mirror advertises Apache-2.0 metadata; that metadata does not replace attribution to the original dataset or its CDLA terms. The CDLA permits sharing data when the agreement accompanies it, and permits sharing computational results. This project adopts a conservative data-minimization policy: raw and recovered programmer source are ignored by Git, whereas pair IDs, split IDs, numeric derived features and aggregate results are included with attribution and the license. Do not force-add ignored source files.

No code from the original archive is executed. No student identity or credentials are required for the analysis. No license is asserted for the team's own code unless the team explicitly chooses one.

## Citation

R. Puri et al., *CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks*, 2021, arXiv:2105.12655.
