%global tl_name iran-bibtex
%global tl_revision 76790

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.4.3
Release:	%{tl_revision}.1
Summary:	Iran Manual of Style Citation Guide for BibTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/biblio/bibtex/contrib/iran-bibtex
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/iran-bibtex.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/iran-bibtex.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The iran-bibtex package, designed for LaTeX, provides BibTeX styles in
accordance with the guidelines outlined in the Iran Manual of Style (1st
edn., 2016)--citation guide to Persian, and English information sources.
A collection of illustrative examples showcasing the usage of this
package has been meticulously prepared and is accessible in the
package's GitHub repository under the 'examples' sub-directory. To
facilitate alphabetical sorting of references, prioritizing
Persian/Farsi items ahead of English/Latin ones, a dedicated file named
iran-bibtex-cp1256fa.csf is provided for use with this package. This
file, derived from the ascii.csf file, serves the purpose of arranging
references in the desired order. It is important to note that this
package relies on the natbib package, which is automatically loaded.

