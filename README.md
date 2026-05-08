# Sign PDFs

Signing PDFs on Linux can be frustrating. This repo might offer some relief.

## Situation

Some years ago [Okular](https://okular.kde.org/) introduced the possibility to cryptographically sign PDF documents. Great! It helped me in many cases. However, while I have never encountered problems with the cryptographic signature (which is the important part) the visual representation of those signatures (which is purely esthetic) is sometimes suboptimal and seems not not be customizable. Because in some situation the visual representation looks incomplete or broken I got complaints of other people which caused delays and friction in bureaucratic processes.

As an alternative there is the python package [pyhanko](https://github.com/MatthiasValvekens/pyHanko) which offers a command line interface.

## Contribution of this Repo

After quite some trial and error I want to share the current solutions for the following use cases (UC):

1. Signing a PDF form in a prepared signature field
2. Signing a PDF without a prepared field (just by specifying the position)
3. Signing multiple documents (with or without a prepared field) in a batch process.

In all cases the visual representation of the signature should be completely customizable.

To facilitate this I created a bash-function `sign_pdfs` along with some auxiliary files.

## Installation

- clone the repo
- make the script executable: `chmod +x sign_pdf`
- enter password `KXzolC-test-pw-s9Ckp7oZ` (not used elsewhere, only for this test certificate)


### (1) Signing a PDF form in a prepared signature field




## Development:

To prepare `demo-form.pdf` the following command was used to add signature fields to the existing pdf:

- `pyhanko sign addfields --field "1/57,697,130,727/Person1" --field "1/221,697,312,726/Person2" --field "1/392,697,476,724/Person3" demo-form-raw.pdf demo-form.pdf`

The bounding boxes where determined by adding rect annotations with ocular and then using the command

- `grep -a "/Rect" a.pdf | awk -F'[][]' '{ n=split($2, a, " "); j=0; for(i=1; i<=n; i++) if(a[i]!="") printf "%s%.0f", (j++?",":""), a[i]; print "" }'`

to extract the bboxes of those rects.
