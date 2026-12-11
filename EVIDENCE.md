# Stable Studionet evidence

The deployment reached `FINALIZED` and its leader receipt reports `SUCCESS`.
Three of five vote entries were `agree`. The deployed source matched the source in this repository byte for byte.

- [Deployment transaction](https://explorer-studio.genlayer.com/transactions/0xb4bfd66dcea6807b82eb183f3e78774a48f0fbd5ede8d029ee2a8e38c835fffd)
- [Deployment receipt](evidence/deploy-receipt.json)
- [Deployed source digest](evidence/deployed-source.json)

The earlier legacy envelope was rejected with `FeesDistributionMissing` before consensus. The [rejection receipt](evidence/legacy-deploy-receipt.json) records that attempt. The successful deployment used the live fee policy through `genlayer-js@2.2.0`. The deposit used faucet test tokens.

## Certification transaction

The [U+228A U+FE00 certification](https://explorer-studio.genlayer.com/transactions/0x7fa0abad7cb090fc1059d223eefde48e622607c3ecd86a0c823b9098bf4e7942) reached `FINALIZED / FINISHED_WITH_ERROR`. The [receipt](evidence/certify-receipt.json) shows that the deployed runtime's web response lacks the `status_code` attribute. The [finalized-state observation](evidence/certify-status.json) records an empty result.

The [deployed source revision](https://github.com/halihalibt/variation-witness-ic/blob/e3e946cddfdf5fccca9e4d8fb0c8c31f2fc83aa2/contracts/variation_witness.py) remains reproducible. The current source reads the response body directly and requires the pinned SHA-256 before considering either membership or absence. The body-only host fixture and official Unicode snapshot pass locally. The corrected deployment is recorded below.

## Corrected deployment

The [corrected deployment](https://explorer-studio.genlayer.com/transactions/0x7c77ee3d29564d5a9430d33699853d998ccf660d4125ce079efb68b4bf0d8ce9) reached `FINALIZED / SUCCESS` at `0x3D8FC392f71954B2D0cfFD633C975C17a455Da7e`, with 4 of 5 vote entries marked `agree`. The retrieved source matched the current contract byte for byte.

[Deployment receipt](evidence/body-response/deploy-receipt.json) · [Deployed source digest](evidence/body-response/deployed-source.json)

## Corrected certification

The [U+228A U+FE00 certification](https://explorer-studio.genlayer.com/transactions/0xfc2dda1b365291597dcfb7595f8dc35ab1a55ef905e382a97f5d286a2de83af8) reached `FINALIZED / SUCCESS`, with 3 of 5 vote entries marked `agree`. The finalized state returned `LISTED`, Unicode 17.0.0 and the row description “with stroke through bottom members”.

[Certification receipt](evidence/body-response/certify-receipt.json) · [Finalized readback](evidence/body-response/certify-readback.json)
