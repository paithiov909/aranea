# aranea

A small R console and script runner powered by [WebR](https://github.com/r-wasm/webr/) and Node.js.

## Getting started

Requires Node.js 20 or later.

Install aranea globally with npm:

```sh
npm install -g @paithiov909/aranea
```

Then start an interactive R console:

```sh
aranea
```

Running `aranea` without arguments opens an interactive WebR session.

```r
> 1 + 1
[1] 2

> x <- 40
> x + 2
[1] 42
```

Multiline expressions and pasted code are supported. Press Ctrl+C to cancel the current input or computation, and use `q()` to quit.

Sessions start fresh each time and are not automatically restored.

## Working with host files

The directory where you launch aranea is mounted inside WebR as `/workspace` and becomes the R working directory.

For example, if `script.R` and `input.csv` are in your current directory:

```r
getwd()
# [1] "/workspace"

source("script.R")

data <- read.csv("input.csv")
write.csv(data, "output.csv", row.names = FALSE)
```

Files created or modified under `/workspace` are written directly to the corresponding host directory.

## Keeping R packages across sessions

WebR's default package library is temporary, but packages can be installed into a directory inside your workspace and reused across sessions.

For example:

```r
webr::install("ggplot2", lib = ".cache", mount = FALSE)
```

Then add that directory to the library search path in later sessions:

```r
.libPaths(c(.libPaths(), ".cache"))
library(ggplot2)
```

You need to launch aranea from the same host directory for the installed packages to remain available.

## Persistent sessions

aranea can keep a WebR session running in a foreground server process.

Start the server:

```sh
aranea serve
```

Then, from another terminal in the same working directory, evaluate code in that session:

```sh
aranea eval 'x <- 40'
aranea eval 'x + 2'
```

Because the same WebR session is reused, objects in `.GlobalEnv` remain available between evaluations.

Calling `q()` or `quit()` in an evaluation stops the server. The client prints any output from `.Last` and exits with R's status. For example, `aranea eval 'q()'` exits with status `0`, and `aranea eval 'q(save="no", status=7)'` exits with status `7`.

You can also stop the server with:

```sh
aranea shutdown
```

## Running scripts and expressions

You can also run R code without starting an interactive console.

Run a script:

```sh
aranea script.R
```

Evaluate a single expression:

```sh
aranea -e "1 + 1"
```

Script and expression execution runs non-interactively. Visible expression results are printed automatically, while assignments are not.

The R working directory is `/workspace`, corresponding to the host directory where aranea was launched.

For filenames beginning with `-`, use `--`:

```sh
aranea -- -script.R
```

aranea is not intended to be a fully compatible replacement for `Rscript`. In particular, script arguments, `commandArgs()` compatibility, multiple `-e` expressions, and interactive stdin input are not currently supported.

## Limitations

* Currently supports Linux only.
* aranea does not currently provide completion, plot display, a full-screen interface, or persistent command history.
* Installed R packages are not persisted automatically; install them into a host-mounted directory if you want to reuse them.
* Output is line-oriented and may differ slightly from a native R terminal in some edge cases.
* Pager requests such as `?mean`, `help()`, `page()` and `file.show()` print plain text to stdout without interactive paging. The pager only deletes files in WebR’s virtual `/tmp` when requested.
* Viewer, canvas, and similar WebR requests are not supported.
