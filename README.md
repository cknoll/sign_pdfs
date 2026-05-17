This repo is obsolete. Use <https://github.com/cknoll/signpdf-ui> instead.

<br><br><br>

---

---


# Sign PDFs

Signing PDFs on Linux can be frustrating. This repo might offer some relief.


**Note:** A major overhaul for this repo is planned.

## Situation

Some years ago [Okular](https://okular.kde.org/) introduced the possibility to cryptographically sign PDF documents. Great! It helped me in many cases. However, while I have never encountered problems with the cryptographic signature (which is the important part) the visual representation of those signatures (which is purely esthetic) is sometimes suboptimal and seems not not be customizable. Because in some situation the visual representation looks incomplete or broken I got complaints of other people which caused delays and friction in bureaucratic processes.

As an alternative there is the python package [pyhanko](https://github.com/MatthiasValvekens/pyHanko) which offers a command line interface.

## Contribution of this Repo

After quite some trial and error I want to share the current solutions for the following use cases (UC):

1. Signing a PDF form in a prepared signature field.
2. Signing a PDF without a prepared signature field (just by specifying the position).
3. Signing multiple documents (with or without a prepared field) in a batch process.

In all cases the visual representation of the signature should be completely customizable.

To facilitate this I created a bash-function `sign_pdfs` along with some auxiliary files.

## Installation

- clone the repo
- make the script executable: `chmod +x sign_pdf`

## Usage

Note: This repo comes with some example PDFs and an example certificate `test_identity.p12` (self-signed, not used elsewhere).

### Preparation

Sometimes it might be necessary to remove passwords from the pdf as they seem to interfere with the signing process. This also holds for empty passwords `''`.

- `qpdf --password='' --decrypt FILE_original.pdf FILE.pdf 2>&1`

### (1) Signing a PDF form in a prepared signature field

- Detect which signature fields are in the pdf:
    - `./sign_pdfs --detect-fields demo-form-with-sign-fields.pdf`
- Sign field "Person3"
    - Run `./sign_pdfs demo-form-with-sign-fields.pdf Person3 test_identity.p12`.
    - Enter password `KXzolC-test-pw-s9Ckp7oZ` (not used elsewhere, only for this test certificate).

### (2) Signing a PDF without a prepared signature field

- Suppose you have the plain pdf file `demo-form-raw.pdf` and you want to sign below the predefined "Signature"-snippets.
- Use ocular or a similar tool to draw a rectangle annotation to define position and size of where your visual signature representation should appear and save this file as `demo-form-raw-annotated.pdf`
- Use `./sign_pdfs --extract-rects demo-form-raw-annotated.pdf` to extract the bounding boxes of all rects in the pdf. There should be only yours. FYI: the bbox-format is `[x1,y1,x2,y2]`, lower-left → upper-right.
- Use `./sign_pdfs demo-form-raw 1/189,578,356,615/X1 test_identity.p12` and enter the password `KXzolC-test-pw-s9Ckp7oZ`.
    - Explanation of `1/189,578,356,615/X1`: `PAGE`/`BBOX-COORDS`/`Fieldname`.
    The fieldname `X1` was chosen deliberately. Actually, in the "geometry-mode" the name seems not to matter as long as some value is present.

### (3) Signing multiple PDFs

- Use `./sign_pdfs "demo*pdf" 1/189,578,356,615/X1 test_identity.p12`.
    - Caveat: If you forgot the quotes around the glob pattern "demo*pdf" then the glob is expanded before it is passed to the script – which then of course crashes.
    - The above command loops over all files in the current directory matching the pattern. For every file one has to insert (paste) the password of the certificate. This is for security reasons.


## Development:

To prepare `demo-form-with-sign-fields.pdf` the following command was used to add signature fields to the existing pdf:

- `pyhanko sign addfields --field "1/57,697,130,727/Person1" --field "1/221,697,312,726/Person2" --field "1/392,697,476,724/Person3" demo-form-raw.pdf demo-form.pdf`

The bounding boxes where determined by adding rect annotations with ocular and then using the command

- `grep -a "/Rect" FILE.pdf | awk -F'[][]' '{ n=split($2, a, " "); j=0; for(i=1; i<=n; i++) if(a[i]!="") printf "%s%.0f", (j++?",":""), a[i]; print "" }'`

to extract the bboxes of those rects. This grep command is also available as `sign_pdf --extract-rects FILE.pdf`
