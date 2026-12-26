<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="banner-light.svg" />
  <img alt="Muhammad Ridwan, Data Science Undergraduate. Applied Machine Learning · Biomedical AI" src="banner-dark.svg" width="100%" />
</picture>

I am a Data Science undergraduate at Telkom University Surabaya, Indonesia. I study why models that detect acute lymphoblastic leukemia (ALL) in blood-smear images fail on images from another laboratory.

## Research

**[MorphoMix](https://github.com/LhoWann/MorphoMix)** · first of four authors, paper under review

Tests whether changing a cell's stain, size and background during training helps a leukemia classifier work on images from other laboratories. It also measures how much of the label can be guessed from the image background alone. We compare it with three published stain-augmentation methods and with DinoBloom, a model pretrained on blood-cell images, using two test sets from other laboratories. [Code and predictions on Zenodo](https://doi.org/10.5281/zenodo.23556034)

**[Cross-Site Generalization in ALL Cell Classification](https://github.com/LhoWann/cross-site-generalization-all-cell-classification)** · third of five authors, IEEE IBITeC 2026, in press

We trained models on images from Italy and tested them, without fine-tuning, on 10,661 cell images from India. On validation images from the Italian site, every model scored a perfect 1.00 (macro-F1, the F1 score averaged over leukemia and normal cells). On the Indian images, our proposed model fell to 0.55 ± 0.12 over three training runs. The same network without the added augmentations scored 0.56 ± 0.08, so we found no benefit, although three runs could only reveal a large one. The repository includes automated tests and the results of every reported run. [Full results](https://github.com/LhoWann/cross-site-generalization-all-cell-classification/blob/main/docs/RESULTS.md)

## Tools

Used in the projects above: Python, PyTorch, PyTorch Lightning, timm, Hugging Face Hub, OpenCV, scikit-learn, pandas, SciPy.

## Contact

[LinkedIn](https://www.linkedin.com/in/muhammad-ridwan-b95994313)
