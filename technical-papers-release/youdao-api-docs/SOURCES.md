# Sources and editorial traceability

This independent redesign is based on the following public official pages:

1. Text Translation API: https://ai.youdao.com/DOCSIRMA/html/trans/api/wbfy/index.html
   - API endpoint, transport protocol, request fields, v3 signature rule, optional parameters, response fields, examples, supported language codes, service limits, and error codes.
2. Document Translation API: https://ai.youdao.com/DOCSIRMA/html/trans/api/wdfy/index.html
   - Upload/query/download endpoints, request fields, file type and size notes, signature inputs, response fields, task states, language directions, document-related error codes, and sample code.
3. Youdao Zhiyun Open Platform: https://ai.youdao.com/
   - Account setup and service-console reference.

## Important source inconsistencies preserved as audit notes

- The document translation page's Python example contains Python 2-era syntax (`reload(sys)`, `sys.setdefaultencoding`, and `print` statements) despite the Python example heading. This redesign supplies Python 3 examples based on the published request/signature rules.
- The document download section says a JSON `Content-Type` indicates failure, but its displayed failure example contains `errorCode: "0"`, which conflicts with other examples that use `"0"` for success. The redesign does not infer a corrected error code; it recommends inspecting the response content type and confirming the exact failure schema with Youdao.
- The upload parameter table lists several file types, while the service configuration table shows a narrower Word/PDF-to-Word, Chinese-English configuration example. The redesign distinguishes parameter-level formats from account/service-instance capability and advises confirmation in the console.
- The document status field is described as text in the field table, while the sample response shows a numeric value. The redesign recommends tolerant parsing.
- The text translation API documents GET/POST, while the redesign uses POST in examples for consistent form-body handling.

## Verification boundary

The website is a documentation rewrite, not a live conformance test. The code samples have not been executed against a real account. API availability, account permissions, quotas, billing, IP allowlists, supported formats, and language directions can vary and must be checked against current official sources.

Additional implementation notes:
- The text API public page lists a 5,000-character maximum per query, 1,000,000 queries per hour, and 1,200,000 characters per hour in its service-configuration table.
- The document API public page lists task states 1–5 and negative failure/cancel states, plus document-related error codes 18001–18023.
- The document API public page's Python example includes a Base64 upload, query, and download flow; the Python 3 example in this package is a modernization of that published flow, not a provider-certified SDK.
