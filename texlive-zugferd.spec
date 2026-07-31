%global tl_name zugferd
%global tl_revision 79761

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.12
Release:	%{tl_revision}.1
Summary:	ZUGFeRD and Faktur-X invoicing using LaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/zugferd
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/zugferd.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/zugferd.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/zugferd.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(siunitx)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides interfaces to allow creating ZUGFeRD or Faktur-X
invoices with LaTeX including the XML file. It can be used to modify
personal invoicing templates to fulfil the requirements for digital
invoicing without further modification of the invoicing processes.

