# Checkpoint 2 — Langfuse trace and prompt-version evidence

## Verified prompt versions

| Label | Prompt version | Representative trace ID | Correlation ID |
|---|---:|---|---|
| `baseline` | 1 | `108bbe2fab5609887a9532d4ab31ee55` | `cp2-baseline-01` |
| `candidate` | 2 | `1e3cb0309248a8561cf0e917f950dfd4` | `cp2-candidate-01` |
| `production` after promotion | 2 | `aad817d790873ce2c616cb39a34b4dd2` | `cp2-production-01` |
| `production` after rollback | 1 | `02f8760d8ac72386e02aca5330e00284` | `cp2-production-02` |

All traces above have `prompt_name=day13-chat`, the stated `prompt_label`,
the stated `prompt_version`, and `prompt_source=langfuse` metadata.

## Trace count

Twelve real traces were created and read back through the Langfuse API:

- Baseline V1: `108bbe2fab5609887a9532d4ab31ee55`, `659dffeeefa969fa4bc4faa36a43e14c`, `f534592c7fbb3ea18b281e7a0d87331b`, `f429ef209cf8823b0176f2fe7be0d965`, `afdd6c31abdcb01bb6ca8a50b5958100`
- Candidate V2: `1e3cb0309248a8561cf0e917f950dfd4`, `16a960bd79873f2a8dbbebe2ae9f12ff`, `8c66c04f70ec4a33fdd574ee89f126cb`, `1157d2b407b864db4f03f5cb41e1da82`, `acf2f7245b348c73fc1940feb3c65d03`
- Production label operation: `aad817d790873ce2c616cb39a34b4dd2` (V2), `02f8760d8ac72386e02aca5330e00284` (V1 after rollback)

## Prompt label operation

1. V1 was labelled `baseline` and `production`.
2. V2 was created with a concise, evidence-based answer instruction and labelled `candidate`.
3. `production` was promoted to V2 and a trace was created.
4. `production` was rolled back to V1 and a confirming trace was created.

Final state: `production` points to V1; `candidate` points to V2.

## Required UI screenshots

Take authentic screenshots in Langfuse and save them in this directory:

- `CP2_PROMPT_VERSIONS.png`: V1/V2 and labels visible.
- `CP2_ROLLBACK.png`: `production` label pointing back to V1.
- `CP2_TRACES_LIST.png`: trace list containing the IDs above.
- `CP2_TRACES_WATERFALL.png`: waterfall for one representative trace.
