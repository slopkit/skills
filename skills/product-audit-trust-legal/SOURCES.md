# Sources and research notes

These notes record the sources behind the `product-audit-trust-legal` Checks.
They are background, not rules, and not legal advice. All were accessed on
2026-12-06. When a law or standard changes, update the Check and this file
together.

## Licensing

- [No License](https://choosealicense.com/no-permission/), choosealicense.com
  (GitHub). Without a license, default copyright applies and nobody may
  reuse, modify, or share the code. Checks: trust-legal-01.
- [Licenses](https://opensource.org/licenses), Open Source Initiative. The
  list of OSI-approved licenses; only these are "open source" in the OSI
  sense. Checks: trust-legal-02.
- [SPDX License List](https://spdx.org/licenses/) and
  [SPDX License Expressions](https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/),
  SPDX / Linux Foundation. Standard short identifiers and expression syntax
  that manifests and registries use. Checks: trust-legal-02, trust-legal-03.
- [REUSE Specification 3.3](https://reuse.software/spec-3.3/), FSFE.
  `LICENSES/` named by SPDX id, per-file `SPDX-License-Identifier` and
  copyright headers or `REUSE.toml`, checked with the REUSE tool. Checks:
  trust-legal-04.
- [Apache License 2.0, section 4(d)](https://www.apache.org/licenses/LICENSE-2.0#redistribution),
  Apache Software Foundation. Redistributions must carry the `NOTICE` file's
  attribution notices. Checks: trust-legal-04.
- [Developer Certificate of Origin](https://developercertificate.org/), Linux
  Foundation. The `Signed-off-by` attestation many projects use instead of a
  CLA. Checks: trust-legal-05.

## Vulnerability reporting and supply chain

- [RFC 9116: A File Format to Aid in Security Vulnerability Disclosure](https://www.rfc-editor.org/rfc/rfc9116),
  IETF, 2022. `Contact` and `Expires` are required, `Expires` exactly once and
  recommended under a year ahead; served at `/.well-known/security.txt` over
  HTTPS. Checks: trust-legal-11.
- [securitytxt.org](https://securitytxt.org/), the RFC authors. Generator and
  field explanations. Checks: trust-legal-11.
- [Adding a security policy to your repository](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository),
  GitHub Docs. `SECURITY.md` in root, `docs/`, or `.github/` with how to
  report and supported versions. Checks: trust-legal-12.
- [Configuring private vulnerability reporting for a repository](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository),
  GitHub Docs. Owners enable it per repository; reporters then submit
  privately. The REST endpoint
  `GET /repos/{owner}/{repo}/private-vulnerability-reporting` reports the
  state. Checks: trust-legal-13.
- [Confidential issues](https://docs.gitlab.com/user/project/issues/confidential_issues/),
  GitLab Docs. The GitLab channel for private reports. Checks: trust-legal-13.
- [OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md),
  OpenSSF. License, Security-Policy, Dependency-Update-Tool, and
  Vulnerabilities (via OSV) are scored repository hygiene signals. Checks:
  trust-legal-01, trust-legal-12, trust-legal-14.
- [Guide to coordinated vulnerability disclosure for open source projects](https://github.com/ossf/oss-vulnerability-guide),
  OpenSSF. What a maintainer's policy and response process should state.
  Checks: trust-legal-12, trust-legal-13.
- [OSV-Scanner](https://google.github.io/osv-scanner/), Google / OpenSSF.
  Scans lockfiles against the OSV database. Checks: trust-legal-14.
- [Gitleaks](https://github.com/gitleaks/gitleaks), Gitleaks. Scans git
  history for secrets; `--redact` keeps values out of output. Checks:
  trust-legal-15.

## Transport security and headers

- [HTTP Security Response Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html),
  OWASP. Recommended HSTS, CSP, `X-Content-Type-Options`, `Referrer-Policy`,
  framing protection, and removing `Server`/`X-Powered-By` detail. Checks:
  trust-legal-16, trust-legal-17.
- [OWASP Secure Headers Project](https://owasp.org/www-project-secure-headers/),
  OWASP. Maintained header recommendations. Checks: trust-legal-17.
- [HTTP Observatory: tests and scoring](https://developer.mozilla.org/en-US/observatory/docs/tests_and_scoring),
  Mozilla MDN. Grades the same headers; HSTS needs a max-age of at least six
  months to score. Checks: trust-legal-16, trust-legal-17.

## Privacy, cookies, and legal pages

- [GDPR Article 13](https://gdpr-info.eu/art-13-gdpr/), Regulation (EU)
  2016/679. What a privacy notice must tell people when data is collected:
  controller, purposes, legal basis, recipients, transfers, retention, rights.
  Checks: trust-legal-06, trust-legal-07, trust-legal-19.
- [GDPR Article 28](https://gdpr-info.eu/art-28-gdpr/), Regulation (EU)
  2016/679. Processing on behalf of a controller needs a contract (DPA) and
  authorisation for subprocessors. Checks: trust-legal-18, trust-legal-28.
- [Guidelines 2/2023 on the technical scope of Art. 5(3) ePrivacy Directive](https://www.edpb.europa.eu/our-work-tools/documents/public-consultations/2023/guidelines-22023-technical-scope-art-53-eprivacy_en),
  EDPB, v2.0 adopted 7 Oct 2024. Consent rules cover cookies and any storage
  or access on the device, including pixels and local storage. Checks:
  trust-legal-08.
- [Guidelines 05/2020 on consent](https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en),
  EDPB. Consent must be prior, specific, and as easy to refuse or withdraw as
  to give. Checks: trust-legal-08.
- [Digitale-Dienste-Gesetz §5](https://www.gesetze-im-internet.de/ddg/__5.html),
  German Federal Ministry of Justice. The imprint duty for business-like
  digital services (replaced TMG §5 in May 2024). Checks: trust-legal-10.

## Data governance

- [Regulation (EU) 2016/679 (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng),
  EUR-Lex, accessed 2026-12-06. Art. 30: controllers and processors keep a
  record of processing (purposes, categories of data and people, recipients,
  transfers, retention, security measures); the exemption for organisations
  under 250 staff does not cover regular or special-category processing.
  Art. 5(1)(e) and Recital 39: keep data no longer than needed, with time
  limits for erasure or periodic review. Art. 12(3): answer rights requests
  within one month. Art. 17 and 20: erasure, and export in a structured,
  commonly used, machine-readable format. Art. 28(2): under a general
  authorisation, the processor informs the controller of intended changes to
  subprocessors so it can object. Checks: trust-legal-25, trust-legal-26,
  trust-legal-27, trust-legal-28.
- [Documentation (records of processing)](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/documentation/),
  UK Information Commissioner's Office, accessed 2026-12-06 (the page itself
  refused automated fetches; read via search summaries). Start from a data
  map or information audit; the record must reflect current processing; a
  generic list with no links between entries does not meet the duty. Checks:
  trust-legal-25.
- [5.1.1(v) Account deletion](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion),
  Apple App Review, accessed 2026-12-06. Apps that support account creation
  must let people start deletion inside the app since 30 June 2022;
  deactivation is not deletion, and an unnecessarily hard flow fails review.
  Checks: trust-legal-27.
- [Understanding Google Play's app account deletion requirements](https://support.google.com/googleplay/android-developer/answer/13327111),
  Play Console Help, accessed 2026-12-06. An in-app path plus a web link to
  request deletion without reinstalling; deletion covers the data listed in
  the Data safety form and copies held by service providers; any data kept
  for security, fraud, or legal reasons is disclosed. Checks: trust-legal-27.

## EU product law and accessibility

- [European Accessibility Act](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en),
  European Commission. Covers e-commerce, banking, e-books, transport, and
  communication services; applies from 28 June 2025, with microenterprises
  providing services exempt; providers must state how they meet the
  requirements. Checks: trust-legal-21.
- [Cyber Resilience Act: reporting obligations](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting),
  European Commission. Manufacturers report actively exploited
  vulnerabilities and severe incidents via ENISA's platform from 11 Sep 2026;
  the remaining obligations of Regulation (EU) 2024/2847 apply from
  11 Dec 2027; non-commercial open source is out of scope. Checks:
  trust-legal-24.

## Trust signals

- [EUIPO TMview](https://www.tmdn.org/tmview/) and
  [USPTO trademark search](https://tmsearch.uspto.gov/), EUIPO and USPTO.
  Where an owner or counsel searches for conflicting marks; the agent only
  reports what it finds. Checks: trust-legal-22.
- [Unfair or deceptive acts (Section 5 FTC Act) and data security guidance](https://www.ftc.gov/business-guidance/privacy-security),
  US Federal Trade Commission. Privacy and security claims a company makes
  must be true; false claims are enforced as deception. Checks:
  trust-legal-20, trust-legal-09.
- [Incident communication](https://www.atlassian.com/incident-management/incident-communication),
  Atlassian. Public status pages and timely incident updates as a trust
  practice. Checks: trust-legal-23.

## Books and other literature

- *Open (Source) for Business*, third edition, Heather Meeker, 2020.
  Choosing and complying with open source licenses, and inbound contribution terms.
  Checks: trust-legal-02, 04, 05.
- *Open Source Licensing: Software Freedom and Intellectual Property Law*,
  Lawrence Rosen, Prentice Hall, 2004.
  License identity and how licenses combine.
  Checks: trust-legal-03.
