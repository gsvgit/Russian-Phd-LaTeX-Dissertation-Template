# Local development image, kept in parity with CI
# (.github/workflows/build.yaml): the official TeX Live image (Island of TeX),
# scheme-full, rolling latest release. It already ships make, latexmk, biber,
# bibtex8, makeindex, ghostscript and pre-generated font caches; only the
# Liberation fonts (the build default, FONTFAMILY=2 in unix.mk) are added.
FROM texlive/texlive:latest-full

RUN apt-get update && \
    apt-get install -y --no-install-recommends fonts-liberation && \
    rm -rf /var/lib/apt/lists/* && \
    fc-cache -f -v
