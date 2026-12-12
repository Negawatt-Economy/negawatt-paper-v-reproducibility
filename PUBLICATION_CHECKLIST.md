# Publication checklist for Paper V reproducibility materials

**Current status:** Public GitHub repository. Open licences approved. Automated model verification passed on 12 December 2026 for Version 1.0.0. That release preceded Zenodo integration. Version 1.0.1 corrects publication documentation and archival metadata only; its verification and Zenodo DOI remain to be confirmed.

## Authorised publication path

1. Preserve and inspect the research material and publication metadata. Confirm that the 15 scenario calculations, 22 summary checks, and original source file hashes pass. The GitHub Actions workflow is available for this verification.
2. Confirm this repository remains public under the **Negawatt-Economy** organisation. Retain the original Version 1.0.0 tag and release unchanged.
3. Sign in to Zenodo. Link the GitHub account with access to the Negawatt-Economy organisation, select GitHub, choose **Sync now**, and enable `Negawatt-Economy/negawatt-paper-v-reproducibility`. Enable archiving **before** publishing a release.
4. Confirm the Version 1.0.1 candidate passes automated verification and differs from Version 1.0.0 only in publication documentation and archival metadata. In GitHub, create the release with new tag `v1.0.1` targeting the verified commit on `main`, title `Paper V Reproducibility Materials, Version 1.0.1`, and notes stating the documentation-only revision, illustrative scope, and unchanged licences (MIT for code and CC BY 4.0 for data and documents). Publish the release (not a prerelease or draft).
5. Check Zenodo for the ingested release. Confirm its files, attribution (Nigel Grier), licences, resource type, version, and DOI. Confirm the DOI resolves to a public record and the published archive reproduces the released commit.
6. Insert the **actual version DOI** into Paper V's data and materials availability statement and citation record. Do not insert a placeholder DOI into the published paper.
7. Keep the Proof of Conservation Protocol separate. The Protocol is intended for direct Zenodo publication and will have an independent DOI.

## Scientific caveat

The cooling example is a hypothetical calculation (0.85 to 0.55 kW/RT; 1,000 RT; 4,000 equivalent full load hours; 1,200 MWh/year before verification). The financial scenarios are conditional models, not evidence of an NWT market price, a signed contract, or independently verified NWT issuance.

**Paper V manuscript submission remains subject to separate author approval.**
