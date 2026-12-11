# Stable Studionet evidence

The deployment reached `FINALIZED` and its leader receipt reports `SUCCESS`.
Three of five vote entries were `agree`. The deployed source matched the source in this repository byte for byte.

- [Deployment transaction](https://explorer-studio.genlayer.com/transactions/0xb4bfd66dcea6807b82eb183f3e78774a48f0fbd5ede8d029ee2a8e38c835fffd)
- [Deployment receipt](evidence/deploy-receipt.json)
- [Deployed source digest](evidence/deployed-source.json)

The earlier legacy envelope was rejected with `FeesDistributionMissing` before consensus. The [rejection receipt](evidence/legacy-deploy-receipt.json) records that attempt. The successful deployment used the live fee policy through `genlayer-js@2.2.0`. The deposit used faucet test tokens.

## Certification transaction

The [U+228A U+FE00 certification transaction](https://explorer-studio.genlayer.com/transactions/0x7fa0abad7cb090fc1059d223eefde48e622607c3ecd86a0c823b9098bf4e7942) was queued for activation at the timestamp in the [RPC observation](evidence/certify-status.json). The observation contains no validator votes or state readback.
