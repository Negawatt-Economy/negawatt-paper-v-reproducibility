# Private GitHub repository setup and publication gate

This is a prepared source tree for **nigelgrier/negawatt-paper-v-reproducibility**. It contains illustrative calculations only. Nothing in this package is a measured energy savings dataset or evidence of actual NWT issuance.

## Create the private repository on the iMac

1. Install [GitHub CLI](https://cli.github.com/) and ensure `git`, `python3`, and `shasum` are available.
2. Authenticate with the intended personal GitHub account using `gh auth login`.
3. Unzip the package, open Terminal in the `negawatt-paper-v-reproducibility` folder, and run `bash scripts/create_private_repo.sh`.
4. The script checks the author supplied file hashes, runs the model QA, commits the files using your configured Git identity, creates a **private** GitHub repository, and pushes the initial commit. It refuses to replace an existing repository.

The script does **not** create a public repository, publish a GitHub release, connect Zenodo, or issue a DOI. The repository must remain private while licensing, citation metadata, and final author approval are pending.

## Publication gate (later, with explicit author approval)

1. Choose a reuse licence for the code and a suitable licence for research data, plus attribution/usage terms.
2. Complete author and citation metadata, inspect the repository contents for sensitive material, and confirm the calculations against the final manuscript.
3. Set the repository public. Configure the Zenodo GitHub integration and enable the repository **before** publishing the release.
4. Publish a tagged GitHub release (for example `v1.0.0`). Zenodo archives the release and issues the version DOI.
5. Check DOI resolution, metadata, licence, archived files, and the distinction between hypothetical outputs and measured data.
6. Insert the real DOI into Paper V's data availability statement and bibliography. Submission remains subject to separate author approval.

**Formal Proof of Conservation Protocol:** separate work, intended for direct Zenodo publication. Do not put the Protocol in this data repository.
