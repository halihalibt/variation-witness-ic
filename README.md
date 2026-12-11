# Variation Witness

[Initial Studionet deployment](https://explorer-studio.genlayer.com/address/0xC57948EF76F3fb5D3bcddF17395d2BfDD7C936Cb) · [Verification](EVIDENCE.md)

Variation Witness attests whether a base scalar and variation selector are listed in Unicode 17.0.0's standardized variation table. Font tools, text renderers and catalog pipelines can read a shared, version-specific record that includes any Unicode descriptions and positional conditions.

The initial deployment has a web-response compatibility issue. The corrected source passes local fixtures and awaits live verification.

## Query a sequence

Deploy [the contract](contracts/variation_witness.py) with no constructor arguments on Stable Studionet (61999), using `https://studio.genlayer.com/api`. Both arguments are integers representing Unicode code points.

| Call | Result |
| --- | --- |
| `certify(8842, 65024)` | Certifies U+228A U+FE00 against the pinned table. The expected result is `LISTED`. |
| `read_witness(8842, 65024)` | Returns JSON after successful finalization, or an empty string before certification. |
| `certify(65, 65024)` | Checks U+0041 U+FE00. The expected result is `UNLISTED`. |

One permissionless write creates a permanent record per sequence. Invalid scalar and selector inputs, replays, and disagreements leave prior state intact.

## Evidence and equivalence

The leader and each validator fetch and parse the same fixed [Unicode data file](https://www.unicode.org/Public/17.0.0/ucd/StandardizedVariants.txt). The contract requires the pinned SHA-256 before it will consider any result, so an incomplete body cannot become evidence of absence. Validators independently reconstruct the exact sorted rows, version, queried sequence, digest and result, and require equality with the leader. The deterministic contract stores the certificate only after the consensus call returns.

The certificate covers the selected UCD file. Emoji and ideographic variation databases are outside its scope. Glyph availability remains specific to the font and rendering engine. If the publisher changes the bytes or the service becomes unavailable, new certification requires a working pinned source or a new deployment for a new snapshot.

## Verification

Run `python -m unittest discover -s tests -v`. These tests use a mocked host and synthetic fixtures. To additionally check the real Unicode snapshot offline, save the official file and run `UCD_VARIANTS_FILE=/path/to/StandardizedVariants.txt python tests/test_contract.py -v`.
