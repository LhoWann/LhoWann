<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="banner-light.svg" />
  <img alt="Muhammad Ridwan, Data Science Undergraduate. Applied Machine Learning · Biomedical AI" src="banner-dark.svg" width="100%" />
</picture>

I am a Data Science undergraduate at Telkom University Surabaya, Indonesia. I study why models that detect acute lymphoblastic leukemia (ALL) in blood-smear images fail on images from another laboratory.

I am open to part-time and freelance machine learning work now, and to research or full-time roles after I graduate, on-site or remote.

## Research

**[MorphoMix](https://github.com/LhoWann/MorphoMix)** · first of four authors, paper in submission

Tests whether changing a cell's stain, size and background during training helps a leukemia classifier work on images from other laboratories. We compare it with three published stain-augmentation methods and with DinoBloom, a model pretrained on blood-cell images.

Main finding: the image background alone, without the cell, predicts the labels of both public test sets (ROC-AUC 0.87 and 0.96, where 0.5 is chance), so a high score there does not prove that a model reads the cell. In the primary analysis, MorphoMix did not differ significantly from the other methods.

My part: method, code, experiments, analysis and first draft. [Code and predictions on Zenodo](https://doi.org/10.5281/zenodo.23556034)

**[Cross-Site Generalization in ALL Cell Classification](https://github.com/LhoWann/cross-site-generalization-all-cell-classification)** · third of five authors, published at IEEE IBITeC 2026 ([IEEE Xplore](https://ieeexplore.ieee.org/document/11846940))

We trained models on images from Italy and tested them, without fine-tuning, on 10,661 cell images from India. On validation images from the Italian site, every model scored a perfect 1.00 (macro-F1, the F1 score averaged over leukemia and normal cells). On the Indian images, our proposed model fell to 0.55 ± 0.12 over three training runs. The same network without the added augmentations scored 0.56 ± 0.08, so we found no benefit, although three runs can only detect a large effect. The repository includes automated tests and the results of every reported run.

My part: code, experiments, writing and revisions. [Full results](https://github.com/LhoWann/cross-site-generalization-all-cell-classification/blob/main/docs/RESULTS.md)

## Open source

**[CubeK pull request #1448](https://github.com/tracel-ai/cubek/pull/1448)** · open, waiting for review

CubeK provides the GPU kernels of Burn, a deep learning framework in Rust. I [reported](https://github.com/tracel-ai/cubek/issues/1445) that the weight gradients of some 1x1 convolutions came out partly zero on CUDA, and backported the existing upstream fix and its regression test to the 0.3 release. On my GPU, 107 of 200 test runs were wrong before the change and none after.

## Tools

Used in the projects above: Python, PyTorch, PyTorch Lightning, timm, Hugging Face Hub, OpenCV, scikit-learn, pandas, SciPy.

## Contact

[muhammadridwanmr@student.telkomuniversity.ac.id](mailto:muhammadridwanmr@student.telkomuniversity.ac.id) · [LinkedIn](https://www.linkedin.com/in/muhammad-ridwan-b95994313)
