<h1 align="center" id="top">LaTeX Master Thesis Template <a href="https://twitter.com/intent/tweet?text=LaTeX%20Master%20Thesis%20Template.%0D%0ALaTeX%20template%20for%20writing%20your%20superb%20thesis%2e%0D%0A&hashtags=TeXLaTeX"><img src="https://img.shields.io/badge/Tweet--lightgrey?logo=twitter&style=social" alt="Tweet" height="20"/></a></h1>

## :information_source: Introduction

The goal of this template is to provide a nice-looking master thesis dissertation layout, easy to configure and fill in.

> Check [this link](https://dial.uclouvain.be/memoire/ucl/fr/object/thesis:8128) to see an example of what it looks like.

Here is an example preview for the header page, table of content, and other main document items:

<p align="center"><img src="https://raw.githubusercontent.com/academic-templates/tex-master-thesis-template/main/doc/preview-main.png"><br>
<sub><sup>Preview image generated with <a href="https://gist.github.com/dhondta/f57dfde304905644ca5c43e48c249125">this tool</a></sup></sub></p>

Here is an example preview for chapter items, including the chapter heading, summary and discussion pages:

<p align="center"><img src="https://raw.githubusercontent.com/academic-templates/tex-master-thesis-template/main/doc/preview-chapter.png"><br>
<sub><sup>Preview image generated with <a href="https://gist.github.com/dhondta/f57dfde304905644ca5c43e48c249125">this tool</a></sup></sub></p>

Here is an example preview for appendix items, including the appendix heading with a mini table of content:

<p align="center"><img src="https://raw.githubusercontent.com/academic-templates/tex-master-thesis-template/main/doc/preview-appendix.png"><br>
<sub><sup>Preview image generated with <a href="https://gist.github.com/dhondta/f57dfde304905644ca5c43e48c249125">this tool</a></sup></sub></p>


## :card_file_box: Structure

The template is structured in the following way:

- `main.tex`: This is the main TeX file to be compiled. Here you can include chapters, parts and appendices and also configure some settings (e.g. printable version).
- `cover.tex`: This is the cover page with the administrative details of the work. This is to be compiled separately **before** `main.tex` which includes the generated PDF of the cover page.
- `appendices`: This folder contains the appendices, one TeX file for each of them, to be included in `main.tex`.
- `chapters`: This folder contains the chapters, one TeX file for each of them, to be included in `main.tex`.
- `code`: This folder is aimed to contain source files that are displayed in the document with `\codefile` or `\terminalfile`.
- `figures`: This folder is aimed to contain the figures (that is, the pictures to be captioned that are included in the list of figures).
- `icons`: This folder is aimed to contain icons that are used without captions, e.g. these included with special text boxes (like `tip`).
- `logos`: This folder is aimed to contain logos from the university, e.g. for use in a dedicated style for the cover page.
- `parts`: This folder contains every part other than chapters or appendices (i.e. abstract, foreword, references, acronyms, ...), one TeX file for each of them, to be included in `main.tex`.
- `styles`: This folder contains the available styles. Most of the included one should not be edited. Depending on the university, a TeX style could be provided, i.e. for styling the cover page ; this can be configured in `cover.tex`.

## :gear: Compilation

This template requires a TeX distribution with `pdflatex`, `bibtex`, `makeindex` and `makeglossaries` (e.g. [TeX Live](https://www.tug.org/texlive/)) and [Pygments](https://pygments.org) (`pip install Pygments`), used by the `minted` package for highlighting source code.

> `minted` runs Pygments through the `-shell-escape` option, which allows a document to execute commands. Only compile documents that you trust with this option.

From the command line, in the `src` folder:

```sh
pdflatex -shell-escape cover.tex
pdflatex -shell-escape main.tex
bibtex main
makeindex main
makeglossaries main
pdflatex -shell-escape main.tex
pdflatex -shell-escape main.tex
```

> The warning *Please (re)run BibTeX* may remain at the end. It is harmless and comes from `biblatex` when used with `bibtex` and references sorted by order of citation.

The compilation can easilly be configured in [Texmaker](https://en.wikipedia.org/wiki/Texmaker) by defining a *Quick Build Command*:

1. Go to the menu *Options*
2. Select *Configure Texmaker*
3. Go to tab *Quick Build*
4. In the field *User : (...)*, replace the command with:

        pdflatex -shell-escape -synctex=1 -interaction=nonstopmode %.tex|bibtex %.aux|makeindex %.idx|makeglossaries %|pdflatex -shell-escape -synctex=1 -interaction=nonstopmode %.tex|pdflatex -shell-escape -synctex=1 -interaction=nonstopmode %.tex

5. Then click *OK*

When editing the dissertation with [Texmaker](https://en.wikipedia.org/wiki/Texmaker):

1. Open `main.tex`
2. Go to the menu *Options*
3. Select *Define Current Document as "Master Document"*
4. Open any other file than `main.tex` for edition
5. Click on *Quick Build* to compile

This will produce `main.pdf` with all the included chapters, parts and appendices, just like if the focus was on `main.tex`.

## :mortar_board: Making your dissertation

### Adapting the cover pages

You should start this by making your cover pages. Do not forget to compile it *before* compiling `main.tex` as this will include `cover.pdf` (and not the `.tex` file !). As it can be seen in `main.tex`, **two** pages are included from `cover.pdf` ; the heading and trailing pages.

> The reason for this is that the cover page can have a dedicated style configured through the `\documentclass{}` command (e.g. if the university imposes its style for the sake of uniformity). If, in your case, the cover page has no particular style, the related inclusion line in `main.tex` can be modified to include the adapted `cover.tex`.

The banner of your university can be put in `logos/banner.jpg` ; a placeholder is displayed as long as this file does not exist. The address and website on the trailing page are set with `\address{}` and `\website{}` in `cover.tex`.

Up to three authors (`\author`, `\secondauthor`, `\thirdauthor`), three supervisors (`\supervisor`, `\cosupervisor`, `\thirdsupervisor`) and five readers (`\readerone` to `\readerfive`) can be given in `cover.tex`.

You can then start making the dissertation.

### Tuning parts

This template includes multiple pre-filled (self-explanatory) part files of the dissertation, whose some are to be adapted and others should not be modified.

Parts that you should adapt:

- `parts/abstract.tex`
- `parts/abstract-translated.tex`, i.e. the abstract in another language ; set this language both in this file and in `main.tex` (`\babelprovide[import]{french}`), or remove its `\include` from `main.tex` if you do not need it
- `parts/acknowledgements.tex`
- `parts/acronyms.tex`
- `parts/dedication.tex`
- `parts/bibliography.bib`
- `parts/foreword.tex`
- `parts/glossary.tex`
- `parts/hyperlinks.tex`

Parts that you should not adapt:

- `parts/index.tex`
- `parts/references.tex`

### Adding chapters

This template has a particular layout for chapters. Each of them starts with a chapter cover page with:

- Above: the chapter title.
- On the left column: an upper and a lower paragraph.
- On the right column: the mini table of content for the chapter.

In LaTeX, this is structured like the following:

```latex
\begin{chaptercover}%
{Chapter title}%
{Left column upper paragraph}%
{Left column lower paragraph}%
{chapter-reference}

Your chapter content.

\end{chaptercover}
```

Once you have written your new chapter in `chapters/my-chapter.tex`, do not forget to include it in `main.tex` (insert a line `\include{chapters/my-chapter}` where relevant).

### Adding appendices

This template also features a particular layout for appendices. As matters separated from the main thread, they do not have cover pages but a mini table of content as well.

In LaTeX, this is structured like the following:

```latex
\begin{appchaptercover}%
{Appendix title}%
{app:appendix-reference}

Your appendix content.

\end{appchaptercover}
```

Then include it in `main.tex`, after `\appendix`. With `\specialinclude`, the appendices can be left out of the document while keeping their lines in the table of contents, by setting `\displayappendices` to `false` in `main.tex`:

```latex
\specialinclude{appendices/my-appendix}{Appendix title}{app:appendix-reference}
```

An appendix can also include an external PDF (i.e. when you don't want to reformat in your dissertation a previous document you made):

```latex
\includeappchaptercover{Appendix title}%
{app:appendix-reference}%
{appendices/some.pdf}%
{.8}% scale of 1st page
{.9}% scale of other pages
{-80}% vertical offset of 1st page
{-25}% vertical offset of other pages
{PDF Title (optional)}
```


### Using the available elements

The chapters of the example show most of the elements that are available in this template ; compile it or look at `chapters/chapter1.tex` and `chapters/chapter2.tex` for how to use them.

| **Element** | **Environments and commands** |
|---|---|
| Text | `\feature` (color of the theme), `\smallepigraph{width}{quote}{author}`, `\hrulecentered` |
| Alert boxes | `info`, `tip`, `warning`, `standard` |
| Other boxes | `infobox`, `projectdata`, `dashedbox`, `solutiondata`, `solutiondata2`, `framedsubsubsection`, `example`, `observation`, `findings`, `summary`, `discussion`, `\technique`, `\colorboxeditems`, `\colorboxednumbers` |
| Objectives | `savedenv`, `\printsaved`, `\printallsaved`, `\objectives`, or `chapterobjectives` for writing them directly in a chapter |
| Research questions | `researchquestions` with `\question{label}`, then `\Cref{label}` (e.g. *RQ1*) |
| Tables | `tools`, `characteristics`, `features`, `controls`, `twocoltab`, `threecoltab`, `results` (with `\meanstd` and `\best`), `picturetab` (with `\picturerow`), or `datatable` for custom columns, with `\celleq` (equations), `\gcite` and `\new` (sources) |
| Timelines | `vtimeline`, with `\timelinecite{key}` (row from the bibliography) or `\timelinecite*{key}` (same year as the previous row) |
| Figures | `\newfigure{width}{filename}{caption}` ; for pictures split over several pages, start the next `figure` with `\ContinuedFloat` |
| Source code | `code`, `snippet` (no caption), `\codefile[options]{file}{caption}{label}`, `\codefile*[options]{file}` (no caption), all highlighted by Pygments |
| Terminals | `terminal`, with `\NU` and `\SU` (prompts), `\Folder` and `\Executable` (colors of `ls`), `\INFO`, `\WARNING`, ... (log levels), `\Snipped`, `\Timing`, `\progressbar`, or `\terminalfile{file}` for showing a script |
| File trees | `\dirtree`, with `\DTcomment` (comments on the right) |
| Icons | `\icon{filename}`, `\linux`, `\win`, ..., `\cmark`, `\xmark` |
| Hyperlinks | `\link{key}` (text), `\linklong{key}` (address), `\linknote{key}` (address in a footnote), with the links defined in `parts/hyperlinks.tex` |
| Acronyms | `\acrshort{key}`, `\acrlong{key}`, `\acrfull{key}`, or `\ac{key}` (full the first time, then short), with the acronyms defined in `parts/acronyms.tex` |
| References | `\Cref{label}`, which adds the type of the element (e.g. *Figure 3.1*) ; `\acite{key}` (e.g. *In 2011, Doe et al. [2]*) |
| Named items | `\defitem{some_name}`, then `\refitem{some_name}` for a link to the definition |
| Drafting | `\todo`, `\todo[some note]`, `\toberefined` |

### Making tables

The first optional argument of a table is its caption, possibly followed by a short one for the *List of Tables*. The next argument is its label, to be referenced with `\Cref{table:my-label}`.

```latex
% two or three columns: headers, then widths ; the last column takes the remaining width
\begin{twocoltab}[Long caption][Short caption]{my-label}{Name}{Description}{3cm}
First & Some description \\
Second & Some other description \\
\end{twocoltab}

% results: width of the first column, then headers ; the other columns are spread evenly
\begin{results}[Results (\%)]{my-results}{3cm}{Model,Accuracy,Recall}
First model & \meanstd{91.20}{0.41} & \best{95.10} \\
\end{results}

% any other table: columns, then headers
\begin{datatable}[Caption]{my-table}{L{4cm}|C{3cm}}{\hf{4cm}{Name} & \hf{3cm}{Supported}}
First & \cmark \\
\end{datatable}
```

The rows of a timeline can be made from the bibliography:

```latex
\begin{vtimeline}[Related works]{my-timeline} % \Cref{timeline:my-timeline}
\timelinecite{article-identifier}
\timelinecite{book-identifier}[Another title][2012][Doe]
\end{vtimeline}
```

### Showing source code

Source code can be written in the document or loaded from a file ; it is referenced with `\Cref{code:my-label}`. The options are `language`, `width`, `highlightlines`, `highlightcolor`, `fontsize` and `style`, plus `firstline` and `lastline` for files.

```latex
\begin{code}[language=python,highlightlines={2}]{Caption}{my-label}
def double(x):
    return 2 * x
\end{code}

\codefile[language=python,firstline=7,lastline=12]{code/example.py}{Caption}{my-file}
```

> The `code` environment stays on a single page ; use `\codefile` for long source code.

### Showing file trees

Each element of a tree starts with its level and ends with a dot. It is shown as a folder when it contains other elements or when its name ends with a slash.

```latex
\dirtree{%
.1 src.
.2 chapters.
.3 chapter1.tex \DTcomment{some comment}.
.2 figures/.
.2 main.tex.
}
```

### Showing terminals

The `terminal` environment looks like the default terminal of Ubuntu 24.04 LTS, or like its light variant when `\printversion` is set to `true` in `main.tex`. Commands are put between back quotes:

```latex
\begin{terminal}[width=.8\linewidth]
`\NU{ls -l}`
drwxrwxr-x 2 user user 4096 Jan  1 10:00 `\Folder{chapters}`
`\SU{apt update}`
\end{terminal}
```

The prompt, the title of the window and the font size can be changed by redefining `\terminaluser`, `\terminalhost`, `\terminalpath`, `\terminaltitle` and `\terminalfontsize`. For a single terminal, use the options `title` and `fontsize` (in points), e.g. `\begin{terminal}[title={root@host: /etc},fontsize=7]`.

A script can be shown with `\terminalfile[options]{code/example.sh}` ; its name is used as the title and it can span several pages.

The fonts in `styles/fonts` are derived from the Ubuntu Font Family and distributed under the [Ubuntu Font Licence](src/styles/fonts/LICENCE.txt).

### Referencing things by name

Research questions are numbered automatically. Named items, like features or parameters, are defined once and then link to their definition ; their underscores do not need to be escaped.

```latex
\begin{researchquestions}
  \question{rq:first} What is the first question ?
\end{researchquestions}

As stated in \Cref{rq:first}, ... % RQ1

The parameter \defitem{block_size} is the size of a block. Later, \refitem{block_size} is a link.

\acite{article-identifier} proposed something. % In 2011, Doe et al. [2] proposed something.
```

### Repeating content

Some content can be saved under a name with the `savedenv` environment, then displayed anywhere later in the document with `\printsaved`. This is useful for recalling objectives from the introduction at the beginning of the related chapters. Note that `savedenv` does **not** display the content by itself.

```latex
% in the introduction
\begin{savedenv}[objbackground]
\begin{enumerate}[label=\Alph* --,align=left,itemsep=.1cm]
  \item Objective 1.
  \item Objective 2.
\end{enumerate}
\end{savedenv}
\printsaved{objbackground}

% at the beginning of the chapter, in a box
\objectives{objbackground}
```

### Changing the colors

The two colors of the theme, `FirstBlue` (dark) and `SecondBlue` (light), are defined in `styles/customcolors.sty`. Changing them there applies to the cover pages, the chapters, the boxes and the other elements. Do not forget to compile `cover.tex` again.


## :star: Related Projects

You may also like these:

- [TeX Book Template](https://github.com/academic-templates/tex-book-template): A template for writing a nice book with LaTeX.
- [TeX Cheat Sheet Template](https://github.com/academic-templates/tex-cheat-sheet-template): A template for creating a nice cheat sheet with LaTeX.
- [TeX Course Index Template](https://github.com/academic-templates/tex-course-index-template): A template for writing a condensed course index leveraging LaTeX indexing.
- [TeX Poster Template](https://github.com/academic-templates/tex-poster-template): A template for creating a nice scientific poster with LaTeX.
- [TeX Slideshow Template](https://github.com/academic-templates/tex-slideshow-template): A template for making a nice presentation with LaTeX.


<p align="center"><a href="#top"><img src="https://img.shields.io/badge/Back%20to%20top--lightgrey?style=social" alt="Back to top" height="20"/></a></p>

