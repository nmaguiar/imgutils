```yaml
╭ [0] ╭ Target: nmaguiar/imgutils:build-lite (alpine 3.25.0_alpha20261128) 
│     ├ Class : os-pkgs 
│     ╰ Type  : alpine 
╰ [1] ╭ Target         : usr/bin/crictl 
      ├ Class          : lang-pkgs 
      ├ Type           : gobinary 
      ├ Packages        
      ╰ Vulnerabilities ╭ [0]  ╭ VulnerabilityID : CVE-2026-128085 
                        │      ├ VendorIDs                           
                        │      │                  ───────────────────
                        │      │                  GHSA-q7gw-24fr-5p69
                        │      │                  
                        │      ├ PkgID           : go.opentelemetry.io/otel/sdk@v1.46.0 
                        │      ├ PkgName         : go.opentelemetry.io/otel/sdk 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/go.opentelemetry.io/otel/sdk@v1.46.0 
                        │      │                  ╰ UID : 9f1dff500a652e8c 
                        │      ├ InstalledVersion: v1.46.0 
                        │      ├ FixedVersion    : 1.47.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-128085 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:0bb1ad576c05703c888b4daf53e8eb8401665e3616e9c5d709e66
                        │      │                   19e3edc4670 
                        │      ├ Title           : go.opentelemetry.io/otel/sdk:
                        │      │                   go.opentelemetry.io/otel/sdk/log:
                        │      │                   go.opentelemetry.io/otel/trace: OpenTelemetry-Go: Denial of
                        │      │                   Service via attribute truncation bypass using Unicode
                        │      │                   replacement characters 
                        │      ├ Description     : OpenTelemetry-Go is the Go implementation of OpenTelemetry.
                        │      │                   From SDK version 1.33.0, SDK log version 0.9.0, and trace
                        │      │                   version 1.35.0 until version 1.47.0, the
                        │      │                   AttributeValueLengthLimit and WithAttributeValueLengthLimit
                        │      │                   truncation paths in sdk/internal/attrnorm,
                        │      │                   sdk/log/internal/attrnorm, and trace/auto.go do not count
                        │      │                   valid U+FFFD replacement characters. This is a distinct
                        │      │                   incomplete-fix defect in the replacement truncation code
                        │      │                   introduced by the remediation for CVE-2026-81869. Values
                        │      │                   composed of or dominated by those characters can therefore
                        │      │                   exceed the configured character and memory bound in span,
                        │      │                   log-record, and auto-instrumentation trace attributes.
                        │      │                   Attacker-controlled telemetry attributes can increase
                        │      │                   retained memory and pipeline pressure, while confidentiality
                        │      │                    and integrity are not affected. This issue is fixed in
                        │      │                   version 1.47.0. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-135
                        │      │                  CWE-770
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon: 2 
                        │      │                  ├ azure : 2 
                        │      │                  ├ ghsa  : 2 
                        │      │                  ╰ redhat: 2 
                        │      ├ CVSS             ╭ ghsa   ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N
                        │      │                  │        │           /A:L 
                        │      │                  │        ╰ V3Score : 5.3 
                        │      │                  ╰ redhat ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N
                        │      │                           │           /A:L 
                        │      │                           ╰ V3Score : 5.3 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-128085       
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-128085              
                        │      │                  https://github.com/open-telemetry/opentelemetry-go           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/commit/017
                        │      │                  b08c7f1018b619991aaf6b2299d4beb9da1d3                        
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/sdk/log/v1.47.0                                           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/sdk/v1.47.0                                               
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/trace/v1.47.0                                             
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/security/a
                        │      │                  dvisories/GHSA-q7gw-24fr-5p69                                
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-128085             
                        │      │                                                                               
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-128085             
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-11-13T19:19:31.193Z 
                        │      ╰ LastModifiedDate: 2026-11-18T05:19:02.727Z 
                        ├ [1]  ╭ VulnerabilityID : CVE-2026-128085 
                        │      ├ VendorIDs                           
                        │      │                  ───────────────────
                        │      │                  GHSA-q7gw-24fr-5p69
                        │      │                  
                        │      ├ PkgID           : go.opentelemetry.io/otel/trace@v1.46.0 
                        │      ├ PkgName         : go.opentelemetry.io/otel/trace 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/go.opentelemetry.io/otel/trace@v1.46.0 
                        │      │                  ╰ UID : 8ef57ad6f99b3f9b 
                        │      ├ InstalledVersion: v1.46.0 
                        │      ├ FixedVersion    : 1.47.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-128085 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:784494b367fc48f8ad7f882a5a3796bf1bbcb1432ee1c82518b69
                        │      │                   8558d896837 
                        │      ├ Title           : go.opentelemetry.io/otel/sdk:
                        │      │                   go.opentelemetry.io/otel/sdk/log:
                        │      │                   go.opentelemetry.io/otel/trace: OpenTelemetry-Go: Denial of
                        │      │                   Service via attribute truncation bypass using Unicode
                        │      │                   replacement characters 
                        │      ├ Description     : OpenTelemetry-Go is the Go implementation of OpenTelemetry.
                        │      │                   From SDK version 1.33.0, SDK log version 0.9.0, and trace
                        │      │                   version 1.35.0 until version 1.47.0, the
                        │      │                   AttributeValueLengthLimit and WithAttributeValueLengthLimit
                        │      │                   truncation paths in sdk/internal/attrnorm,
                        │      │                   sdk/log/internal/attrnorm, and trace/auto.go do not count
                        │      │                   valid U+FFFD replacement characters. This is a distinct
                        │      │                   incomplete-fix defect in the replacement truncation code
                        │      │                   introduced by the remediation for CVE-2026-81869. Values
                        │      │                   composed of or dominated by those characters can therefore
                        │      │                   exceed the configured character and memory bound in span,
                        │      │                   log-record, and auto-instrumentation trace attributes.
                        │      │                   Attacker-controlled telemetry attributes can increase
                        │      │                   retained memory and pipeline pressure, while confidentiality
                        │      │                    and integrity are not affected. This issue is fixed in
                        │      │                   version 1.47.0. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-135
                        │      │                  CWE-770
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon: 2 
                        │      │                  ├ azure : 2 
                        │      │                  ├ ghsa  : 2 
                        │      │                  ╰ redhat: 2 
                        │      ├ CVSS             ╭ ghsa   ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N
                        │      │                  │        │           /A:L 
                        │      │                  │        ╰ V3Score : 5.3 
                        │      │                  ╰ redhat ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N
                        │      │                           │           /A:L 
                        │      │                           ╰ V3Score : 5.3 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-128085       
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-128085              
                        │      │                  https://github.com/open-telemetry/opentelemetry-go           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/commit/017
                        │      │                  b08c7f1018b619991aaf6b2299d4beb9da1d3                        
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/sdk/log/v1.47.0                                           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/sdk/v1.47.0                                               
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/trace/v1.47.0                                             
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/security/a
                        │      │                  dvisories/GHSA-q7gw-24fr-5p69                                
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-128085             
                        │      │                                                                               
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-128085             
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-11-13T19:19:31.193Z 
                        │      ╰ LastModifiedDate: 2026-11-18T05:19:02.727Z 
                        ├ [2]  ╭ VulnerabilityID : CVE-2026-56864 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6180
                        │      │                  
                        │      ├ PkgID           : golang.org/x/mod@v0.38.0 
                        │      ├ PkgName         : golang.org/x/mod 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/mod@v0.38.0 
                        │      │                  ╰ UID : 63cca0857347afbd 
                        │      ├ InstalledVersion: v0.38.0 
                        │      ├ FixedVersion    : 0.40.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-56864 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:89c40905869d74b480486497a0466bb8cda7862828b7e032638c7
                        │      │                   ea94e74d81e 
                        │      ├ Title           : golang.org/x/mod/sumdb: golang.org/x/mod/sumdb: Integrity
                        │      │                   bypass via malicious GOSUMDB 
                        │      ├ Description     : A malicious GOSUMDB was capable of serving arbitrary module
                        │      │                   content not contained within the transparency log. This
                        │      │                   attack allows for a coordinating GOPROXY and GOSUMDB to
                        │      │                   serve a client malicious module content that cannot be
                        │      │                   detected by evaluating the transparency log. In order to
                        │      │                   determine if you have been affected:   rm -r go.sum
                        │      │                   go.work.sum vendor/ && go mod tidy 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-347
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon : 3 
                        │      │                  ├ bitnami: 3 
                        │      │                  ├ photon : 3 
                        │      │                  ╰ redhat : 3 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:
                        │      │                  │         │           N/A:N 
                        │      │                  │         ╰ V3Score : 7.5 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:
                        │      │                            │           H/A:N 
                        │      │                            ╰ V3Score : 8.1 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-56864    
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-56864           
                        │      │                  https://go.dev/cl/815000                                 
                        │      │                  https://go.dev/cl/815020                                 
                        │      │                  https://go.dev/issue/80745                               
                        │      │                  https://groups.google.com/g/golang-announce/c/94pEornpRlI
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-56864          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6180                     
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-56864          
                        │      │                  
                        │      ├ PublishedDate   : 2026-08-13T22:17:22.677Z 
                        │      ╰ LastModifiedDate: 2026-09-03T16:37:52.17Z 
                        ├ [3]  ╭ VulnerabilityID : CVE-2026-56865 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6179
                        │      │                  
                        │      ├ PkgID           : golang.org/x/mod@v0.38.0 
                        │      ├ PkgName         : golang.org/x/mod 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/mod@v0.38.0 
                        │      │                  ╰ UID : 63cca0857347afbd 
                        │      ├ InstalledVersion: v0.38.0 
                        │      ├ FixedVersion    : 0.40.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-56865 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:e5b908ce81d5cdc83a9e30c1d2d8c8c5e653f2d4ef47559c0926b
                        │      │                   867f5ca8e46 
                        │      ├ Title           : golang.org/x/mod/sumdb/tlog: golang.org/x/mod/sumdb/tlog:
                        │      │                   Supply chain compromise via transparency log tile
                        │      │                   verification bypass 
                        │      ├ Description     : A malicious GOPROXY was previously capable of forging up to
                        │      │                   two sumdb tiles that allow for a requested module to bypass
                        │      │                   the GOSUMDB check and persist attacker-controlled module
                        │      │                   content to a local Go module cache. This attack allows for a
                        │      │                    malicious GOPROXY to serve malicious module content that
                        │      │                   cannot be detected by evaluating the transparency log. All
                        │      │                   tiles are now correctly verified against their parents. In
                        │      │                   order to determine if you have been affected:   rm -r go.sum
                        │      │                    go.work.sum vendor/ && go mod tidy 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-347
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon : 3 
                        │      │                  ├ azure  : 3 
                        │      │                  ├ bitnami: 3 
                        │      │                  ├ photon : 3 
                        │      │                  ├ redhat : 3 
                        │      │                  ╰ ubuntu : 2 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:
                        │      │                  │         │           H/A:H 
                        │      │                  │         ╰ V3Score : 8.4 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:
                        │      │                            │           H/A:H 
                        │      │                            ╰ V3Score : 8.8 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-56865    
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-56865           
                        │      │                  https://github.com/golang/go/issues/80744                
                        │      │                  https://go.dev/cl/814960                                 
                        │      │                  https://go.dev/cl/815020                                 
                        │      │                  https://go.dev/issue/80744                               
                        │      │                  https://groups.google.com/g/golang-announce/c/94pEornpRlI
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-56865          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6179                     
                        │      │                  https://ubuntu.com/security/notices/USN-8935-1           
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-56865          
                        │      │                  
                        │      ├ PublishedDate   : 2026-08-13T22:17:22.797Z 
                        │      ╰ LastModifiedDate: 2026-09-03T16:37:52.17Z 
                        ├ [4]  ╭ VulnerabilityID : CVE-2026-78661 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6860
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.62.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78661 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:594f8aff1805b2233f9e801bd956dd648278d67c24d05c134126c
                        │      │                   657ff807d9d 
                        │      ├ Title           : golang.org/x/net/html: golang.org/x/net/html: Denial of
                        │      │                   Service via crafted HTML input 
                        │      ├ Description     : When coalescing adjacent text nodes in addText and
                        │      │                   fosterParent, appending to an existing TextNode's Data via
                        │      │                   string concatenation (n.Data += text) reallocated and copied
                        │      │                    the accumulated string on every token. Inputs containing
                        │      │                   many short text runs separated by ignored end tags (such as
                        │      │                   "a</x>") caused O(n^2) allocations and byte copies.
                        │      │                   Accumulate coalesced text in per-node byte slices during
                        │      │                   parsing and materialize Data strings once at the end of
                        │      │                   parse. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-407
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon: 3 
                        │      │                  ├ azure : 2 
                        │      │                  ╰ redhat: 3 
                        │      ├ CVSS             ─ redhat ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N
                        │      │                           │           /A:H 
                        │      │                           ╰ V3Score : 7.5 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-78661    
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-78661           
                        │      │                  https://go.dev/cl/849365                                 
                        │      │                  https://go.dev/issue/82224                               
                        │      │                  https://groups.google.com/g/golang-announce/c/sqrs2vTx_Xs
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-78661          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6860                     
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-78661          
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-27T22:18:05.93Z 
                        │      ╰ LastModifiedDate: 2026-11-04T17:17:37.673Z 
                        ├ [5]  ╭ VulnerabilityID : CVE-2026-78669 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6611
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.60.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78669 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:51c73511365377d9a2b240308d33d8663959846c7955f560d6ab2
                        │      │                   219a54c2004 
                        │      ├ Title           : net/http: net/http/internal/http2: golang.org/x/net/http2:
                        │      │                   net/http: Denial of Service via excessive HTTP/2 SETTINGS
                        │      │                   frames 
                        │      ├ Description     : A malicious HTTP/2 peer can cause excessive CPU consumption
                        │      │                   in the client or server by opening a large number of streams
                        │      │                    and then sending many small SETTINGS frames containing
                        │      │                   SETTINGS_INITIAL_WINDOW_SIZE values. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-405
                        │      │                  
                        │      ├ VendorSeverity   ╭ alma       : 3 
                        │      │                  ├ amazon     : 3 
                        │      │                  ├ azure      : 3 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ├ oracle-oval: 3 
                        │      │                  ├ redhat     : 3 
                        │      │                  ├ rocky      : 3 
                        │      │                  ╰ ubuntu     : 2 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                  │         │           N/A:H 
                        │      │                  │         ╰ V3Score : 7.5 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                     
                        │      │                  ──────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/errata/RHSA-2026:88189              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:98479              
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-78669         
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-78669                
                        │      │                  https://bugzilla.redhat.com/2548336                           
                        │      │                  https://bugzilla.redhat.com/2548344                           
                        │      │                  https://bugzilla.redhat.com/2556068                           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2515815           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2515820           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2515827           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2515838           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2515839           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548336           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548344           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2556068           
                        │      │                  https://creativecommons.org/licenses/by/4.0/                  
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-111943
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-33818 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56853 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56858 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56860 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56862 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78669 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97031 
                        │      │                  https://errata.almalinux.org/8/ALSA-2026-88189.html           
                        │      │                  https://errata.rockylinux.org/RLSA-2026:98479                 
                        │      │                  https://github.com/golang/go/issues/81742                     
                        │      │                  https://go.dev/cl/847186                                      
                        │      │                  https://go.dev/cl/847308                                      
                        │      │                  https://go.dev/issue/81742                                    
                        │      │                  https://groups.google.com/g/golang-announce/c/U2fTuyDJznI     
                        │      │                  https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs     
                        │      │                  https://linux.oracle.com/cve/CVE-2026-78669.html              
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-98617.html          
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-78669               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6611                          
                        │      │                  https://ubuntu.com/security/notices/USN-8935-1                
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-78669               
                        │      │                  https://www.openwall.com/lists/oss-security/2026/10/08/9      
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-08T23:17:04.01Z 
                        │      ╰ LastModifiedDate: 2026-10-09T17:16:49.857Z 
                        ├ [6]  ╭ VulnerabilityID : CVE-2026-78659 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6603
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.60.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78659 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:8288c1bc6c36789f474b59573abeaa7581dfc406d88446482ae4e
                        │      │                   877a4f0bf95 
                        │      ├ Title           : net/http: golang.org/x/net/http2: golang: net/http: Denial
                        │      │                   of Service via HTTP/2 trailer header memory exhaustion 
                        │      ├ Description     : When "Trailer" headers are sent by a client, the HTTP server
                        │      │                    internally uses the header values to populate the
                        │      │                   Request.Trailer map passed to the server handler. Because
                        │      │                   Request.Trailer is a map, each entry incurs memory overhead.
                        │      │                    For HTTP/2 servers, a malicious client can exploit this by
                        │      │                   sending a "Trailer" header that declares a large number of
                        │      │                   fields, causing the server to allocate a disproportionate
                        │      │                   amount of memory while bypassing Server.MaxHeaderValueCount
                        │      │                   and Server.MaxHeaderBytes limits. This exploit is not
                        │      │                   applicable for HTTP/1 servers, which do not support
                        │      │                   multiplexing a large number of requests over one TCP
                        │      │                   connection, and whose Server.MaxHeaderBytes are calculated
                        │      │                   differently. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-405
                        │      │                  
                        │      ├ VendorSeverity   ╭ alma       : 3 
                        │      │                  ├ amazon     : 3 
                        │      │                  ├ azure      : 3 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ├ oracle-oval: 2 
                        │      │                  ├ redhat     : 2 
                        │      │                  ├ rocky      : 3 
                        │      │                  ╰ ubuntu     : 2 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                  │         │           N/A:H 
                        │      │                  │         ╰ V3Score : 7.5 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                     
                        │      │                  ──────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86196              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86203              
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-78659         
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-78659                
                        │      │                  https://bugzilla.redhat.com/2548334                           
                        │      │                  https://bugzilla.redhat.com/2548336                           
                        │      │                  https://bugzilla.redhat.com/2548344                           
                        │      │                  https://bugzilla.redhat.com/2556068                           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548334           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548335           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548336           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548337           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548338           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548339           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548340           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548341           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548342           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548343           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548344           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548345           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548346           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548347           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2556068           
                        │      │                  https://creativecommons.org/licenses/by/4.0/                  
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-111943
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56866 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78659 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78660 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78663 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78667 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78669 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94439 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94440 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94444 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94447 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94448 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97030 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97031 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97032 
                        │      │                  https://errata.almalinux.org/8/ALSA-2026-86203.html           
                        │      │                  https://errata.rockylinux.org/RLSA-2026:86196                 
                        │      │                  https://github.com/golang/go/issues/81857                     
                        │      │                  https://go.dev/cl/847185                                      
                        │      │                  https://go.dev/cl/847314                                      
                        │      │                  https://go.dev/issue/81857                                    
                        │      │                  https://groups.google.com/g/golang-announce/c/U2fTuyDJznI     
                        │      │                  https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs     
                        │      │                  https://linux.oracle.com/cve/CVE-2026-78659.html              
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-104779.html         
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-78659               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6603                          
                        │      │                  https://ubuntu.com/security/notices/USN-8935-1                
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-78659               
                        │      │                  https://www.openwall.com/lists/oss-security/2026/10/08/9      
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-08T23:17:03.27Z 
                        │      ╰ LastModifiedDate: 2026-10-09T16:35:35.9Z 
                        ├ [7]  ╭ VulnerabilityID : CVE-2026-78660 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6610
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.60.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78660 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:342f506b36a090a5f995ffbca2344062f375225eb6e709bddd34e
                        │      │                   f00613f2b6b 
                        │      ├ Title           : net/http: golang: golang.org/x/net/http2: net/http: HTTP
                        │      │                   response smuggling via malformed HTTP/2 framing headers 
                        │      ├ Description     : Historically, we have been rather lax about malformed
                        │      │                   framing-related headers in our HTTP/2 implementation, as
                        │      │                   they cannot interfere with HTTP/2 framing. However, this
                        │      │                   makes it possible for our HTTP/2 implementation to forward
                        │      │                   responses containing such headers to an HTTP/1 client when
                        │      │                   acting as a reverse proxy. If the HTTP/1 client also does
                        │      │                   not behave strictly enough, this can result in response
                        │      │                   smuggling. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-444
                        │      │                  
                        │      ├ VendorSeverity   ╭ alma       : 3 
                        │      │                  ├ amazon     : 3 
                        │      │                  ├ azure      : 3 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ├ oracle-oval: 2 
                        │      │                  ├ photon     : 3 
                        │      │                  ├ redhat     : 2 
                        │      │                  ├ rocky      : 3 
                        │      │                  ╰ ubuntu     : 2 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                  │         │           H/A:N 
                        │      │                  │         ╰ V3Score : 7.5 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           H/A:N 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                     
                        │      │                  ──────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86203              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:90462              
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-78660         
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-78660                
                        │      │                  https://bugzilla.redhat.com/2548334                           
                        │      │                  https://bugzilla.redhat.com/2548336                           
                        │      │                  https://bugzilla.redhat.com/2548344                           
                        │      │                  https://bugzilla.redhat.com/2556068                           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2402034           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548334           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2556068           
                        │      │                  https://creativecommons.org/licenses/by/4.0/                  
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2025-11395 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-111943
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78660 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78667 
                        │      │                  https://errata.almalinux.org/8/ALSA-2026-86203.html           
                        │      │                  https://errata.rockylinux.org/RLSA-2026:90462                 
                        │      │                  https://github.com/golang/go/issues/81115                     
                        │      │                  https://go.dev/cl/835145                                      
                        │      │                  https://go.dev/cl/836385                                      
                        │      │                  https://go.dev/issue/81115                                    
                        │      │                  https://groups.google.com/g/golang-announce/c/U2fTuyDJznI     
                        │      │                  https://linux.oracle.com/cve/CVE-2026-78660.html              
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-103499.html         
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-78660               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6610                          
                        │      │                  https://ubuntu.com/security/notices/USN-8935-1                
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-78660               
                        │      │                  https://www.openwall.com/lists/oss-security/2026/10/08/9      
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-08T23:17:03.51Z 
                        │      ╰ LastModifiedDate: 2026-10-09T17:16:49.243Z 
                        ├ [8]  ╭ VulnerabilityID : CVE-2026-78663 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6612
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.60.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78663 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:0ce4f91d85baeb0805e8d517120b07770b0f10dfea1dd1a6592ff
                        │      │                   8f21ea2a518 
                        │      ├ Title           : net/http: net/http/internal/http2: golang:
                        │      │                   golang.org/x/net/http2: golang: flow control limit bypass
                        │      │                   via double refund in HTTP/2 server 
                        │      ├ Description     : The HTTP/2 server can refund connection-level flow control
                        │      │                   twice for the same data: Once when a client resets a stream
                        │      │                   (refunding data for any sent-but-unread portion of the
                        │      │                   stream), and again when a request handler reads the buffered
                        │      │                    data. A malicious client can exploit this to bypass the
                        │      │                   configured connection-level flow control limit
                        │      │                   (MaxReceiveBufferPerConnection). Total buffered data is
                        │      │                   still limited by the concurrent stream limit and
                        │      │                   stream-level flow control. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-675
                        │      │                  
                        │      ├ VendorSeverity   ╭ alma   : 3 
                        │      │                  ├ amazon : 3 
                        │      │                  ├ azure  : 3 
                        │      │                  ├ bitnami: 4 
                        │      │                  ├ redhat : 2 
                        │      │                  ├ rocky  : 3 
                        │      │                  ╰ ubuntu : 2 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                  │         │           H/A:H 
                        │      │                  │         ╰ V3Score : 9.1 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:L 
                        │      │                            ╰ V3Score : 5.3 
                        │      ├ References                                                                     
                        │      │                  ──────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86196              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86203              
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-78663         
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-78663                
                        │      │                  https://bugzilla.redhat.com/2548334                           
                        │      │                  https://bugzilla.redhat.com/2548336                           
                        │      │                  https://bugzilla.redhat.com/2548344                           
                        │      │                  https://bugzilla.redhat.com/2556068                           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548334           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548335           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548336           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548337           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548338           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548339           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548340           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548341           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548342           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548343           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548344           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548345           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548346           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548347           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2556068           
                        │      │                  https://creativecommons.org/licenses/by/4.0/                  
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-111943
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56866 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78659 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78660 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78663 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78667 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78669 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94439 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94440 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94444 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94447 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94448 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97030 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97031 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97032 
                        │      │                  https://errata.almalinux.org/8/ALSA-2026-86203.html           
                        │      │                  https://errata.rockylinux.org/RLSA-2026:86196                 
                        │      │                  https://github.com/golang/go/issues/81743                     
                        │      │                  https://go.dev/cl/847187                                      
                        │      │                  https://go.dev/cl/847310                                      
                        │      │                  https://go.dev/issue/81743                                    
                        │      │                  https://groups.google.com/g/golang-announce/c/U2fTuyDJznI     
                        │      │                  https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs     
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-78663               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6612                          
                        │      │                  https://ubuntu.com/security/notices/USN-8935-1                
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-78663               
                        │      │                  https://www.openwall.com/lists/oss-security/2026/10/08/9      
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-08T23:17:03.647Z 
                        │      ╰ LastModifiedDate: 2026-10-09T17:16:49.42Z 
                        ├ [9]  ╭ VulnerabilityID : CVE-2026-97032 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6617
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.60.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97032 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:84cea67b9ce7493700e028b3a028d38a65f0259b7cb555f2d4582
                        │      │                   282513c3124 
                        │      ├ Title           : net/http: net/http/internal/http2: golang:
                        │      │                   golang.org/x/net/http2: net/http: Denial of Service via
                        │      │                   concurrent HPACK encoder modification 
                        │      ├ Description     : HTTP/2 servers could end up crashing due to inadvertently
                        │      │                   modifying its HPACK encoder concurrently. This happens
                        │      │                   because the server modifies the HPACK encoder from two
                        │      │                   goroutines without synchronization: one uses the encoder to
                        │      │                   encode a HEADERS frame as part of a response sent to a
                        │      │                   client and the other modifies the encoder's table size when
                        │      │                   handling a SETTINGS frame containing
                        │      │                   SETTINGS_HEADER_TABLE_SIZE that a client sends. A malicious
                        │      │                   client can repeatedly send a request while changing the
                        │      │                   header table size to crash the server. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-362
                        │      │                  
                        │      ├ VendorSeverity   ╭ alma   : 3 
                        │      │                  ├ amazon : 3 
                        │      │                  ├ azure  : 3 
                        │      │                  ├ bitnami: 3 
                        │      │                  ├ redhat : 2 
                        │      │                  ├ rocky  : 3 
                        │      │                  ╰ ubuntu : 2 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                  │         │           N/A:H 
                        │      │                  │         ╰ V3Score : 7.5 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 5.9 
                        │      ├ References                                                                     
                        │      │                  ──────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86196              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86203              
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-97032         
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97032                
                        │      │                  https://bugzilla.redhat.com/2548334                           
                        │      │                  https://bugzilla.redhat.com/2548336                           
                        │      │                  https://bugzilla.redhat.com/2548344                           
                        │      │                  https://bugzilla.redhat.com/2556068                           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548334           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548335           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548336           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548337           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548338           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548339           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548340           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548341           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548342           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548343           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548344           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548345           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548346           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2548347           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2556068           
                        │      │                  https://creativecommons.org/licenses/by/4.0/                  
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-111943
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56866 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78659 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78660 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78663 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78667 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78669 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94439 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94440 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94444 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94447 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94448 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97030 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97031 
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97032 
                        │      │                  https://errata.almalinux.org/8/ALSA-2026-86203.html           
                        │      │                  https://errata.rockylinux.org/RLSA-2026:86196                 
                        │      │                  https://github.com/golang/go/issues/81867                     
                        │      │                  https://go.dev/cl/847188                                      
                        │      │                  https://go.dev/cl/847313                                      
                        │      │                  https://go.dev/issue/81867                                    
                        │      │                  https://groups.google.com/g/golang-announce/c/U2fTuyDJznI     
                        │      │                  https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs     
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97032               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6617                          
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-97032               
                        │      │                  https://www.openwall.com/lists/oss-security/2026/10/08/9      
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-08T23:17:06.213Z 
                        │      ╰ LastModifiedDate: 2026-10-15T16:18:24.967Z 
                        ├ [10] ╭ VulnerabilityID : CVE-2026-97045 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6866
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.62.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97045 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:faa2f7ee8e42369375516d858193a13d1fab160d4ab26aeb06a96
                        │      │                   f2b688b7103 
                        │      ├ Title           : golang.org/x/net/html: golang.org/x/net/html: Cross-Site
                        │      │                   Scripting via improper namespace handling during HTML
                        │      │                   rendering 
                        │      ├ Description     : In childTextNodesAreLiteral, walking up the tree previously
                        │      │                   stopped at the nearest foreign ancestor once an HTML
                        │      │                   integration point was found. However, that integration point
                        │      │                    may itself be a descendant of an element that was
                        │      │                   foster-parented into a foreign namespace (such as <mglyph>
                        │      │                   or <malignmark> fostered under <mtext>), causing a parser to
                        │      │                    resolve the subtree in a different foreign namespace upon
                        │      │                   re-parsing the rendered output. Continue walking the full
                        │      │                   ancestor chain and verify that every transition from a
                        │      │                   non-empty namespace occurs at an HTML integration point
                        │      │                   before emitting literal text. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                 
                        │      │                  ──────
                        │      │                  CWE-79
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon: 3 
                        │      │                  ├ azure : 2 
                        │      │                  ╰ redhat: 2 
                        │      ├ CVSS             ─ redhat ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L
                        │      │                           │           /A:N 
                        │      │                           ╰ V3Score : 6.1 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-97045    
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97045           
                        │      │                  https://go.dev/cl/855121                                 
                        │      │                  https://go.dev/issue/82622                               
                        │      │                  https://groups.google.com/g/golang-announce/c/sqrs2vTx_Xs
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97045          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6866                     
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-97045          
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-27T22:19:22.613Z 
                        │      ╰ LastModifiedDate: 2026-11-04T17:17:38.33Z 
                        ├ [11] ╭ VulnerabilityID : CVE-2026-97044 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7051
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.64.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97044 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:8bd859d94f30f4adbed76cb2ee6ae1b9fcd3698c4d65bf5911612
                        │      │                   2f3aea8e52b 
                        │      ├ Title           : Conversion of Unicode hostnames to ASCII did not limit the
                        │      │                   maximum siz ... 
                        │      ├ Description     : Conversion of Unicode hostnames to ASCII did not limit the
                        │      │                   maximum size of DNS labels, resulting in potential excessive
                        │      │                    CPU consumption while processing a long, invalid hostname.
                        │      │                   IDNA processing now checks the length of labels for validity
                        │      │                    before conversion. 
                        │      ├ Severity        : UNKNOWN 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97044           
                        │      │                  https://go.dev/cl/851666                                 
                        │      │                  https://go.dev/cl/851765                                 
                        │      │                  https://go.dev/cl/868821                                 
                        │      │                  https://go.dev/cl/868822                                 
                        │      │                  https://go.dev/issue/82374                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7051                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.41Z 
                        │      ╰ LastModifiedDate: 2026-12-10T22:21:08.41Z 
                        ├ [12] ╭ VulnerabilityID : CVE-2026-97047 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7052
                        │      │                  
                        │      ├ PkgID           : golang.org/x/net@v0.58.0 
                        │      ├ PkgName         : golang.org/x/net 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/golang.org/x/net@v0.58.0 
                        │      │                  ╰ UID : 1dec109cafa81b6f 
                        │      ├ InstalledVersion: v0.58.0 
                        │      ├ FixedVersion    : 0.64.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97047 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:90852e63128845d8ecf8180100e22b3f8b7b3760705adaf152623
                        │      │                   c835b8ee21a 
                        │      ├ Title           : A malicious backend returning a very large number of
                        │      │                   trailers could ca ... 
                        │      ├ Description     : A malicious backend returning a very large number of
                        │      │                   trailers could cause excessive consumption in ReverseProxy,
                        │      │                   due to inefficient trailer deduplication in the net/http
                        │      │                   server. The server now handles deduplication of large
                        │      │                   numbers of trailers more efficiently. 
                        │      ├ Severity        : UNKNOWN 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97047           
                        │      │                  https://go.dev/cl/862201                                 
                        │      │                  https://go.dev/cl/868107                                 
                        │      │                  https://go.dev/cl/868481                                 
                        │      │                  https://go.dev/cl/868821                                 
                        │      │                  https://go.dev/issue/82948                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7052                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.54Z 
                        │      ╰ LastModifiedDate: 2026-12-10T22:21:08.54Z 
                        ├ [13] ╭ VulnerabilityID : CVE-2026-97044 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7051
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.4 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.4 
                        │      │                  ╰ UID : 1982482bddfd2084 
                        │      ├ InstalledVersion: v1.27.4 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97044 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:c3c3e4ebbc1cd0f4eb1359f8767514091c69172ef112ad387474a
                        │      │                   f29ba4ca622 
                        │      ├ Title           : Conversion of Unicode hostnames to ASCII did not limit the
                        │      │                   maximum siz ... 
                        │      ├ Description     : Conversion of Unicode hostnames to ASCII did not limit the
                        │      │                   maximum size of DNS labels, resulting in potential excessive
                        │      │                    CPU consumption while processing a long, invalid hostname.
                        │      │                   IDNA processing now checks the length of labels for validity
                        │      │                    before conversion. 
                        │      ├ Severity        : UNKNOWN 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97044           
                        │      │                  https://go.dev/cl/851666                                 
                        │      │                  https://go.dev/cl/851765                                 
                        │      │                  https://go.dev/cl/868821                                 
                        │      │                  https://go.dev/cl/868822                                 
                        │      │                  https://go.dev/issue/82374                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7051                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.41Z 
                        │      ╰ LastModifiedDate: 2026-12-10T22:21:08.41Z 
                        ├ [14] ╭ VulnerabilityID : CVE-2026-97047 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7052
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.4 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.4 
                        │      │                  ╰ UID : 1982482bddfd2084 
                        │      ├ InstalledVersion: v1.27.4 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97047 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:ca86d449969edc4d1d68454a7b45786bab5997c344b11e6b99b11
                        │      │                   0539b262168 
                        │      ├ Title           : A malicious backend returning a very large number of
                        │      │                   trailers could ca ... 
                        │      ├ Description     : A malicious backend returning a very large number of
                        │      │                   trailers could cause excessive consumption in ReverseProxy,
                        │      │                   due to inefficient trailer deduplication in the net/http
                        │      │                   server. The server now handles deduplication of large
                        │      │                   numbers of trailers more efficiently. 
                        │      ├ Severity        : UNKNOWN 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97047           
                        │      │                  https://go.dev/cl/862201                                 
                        │      │                  https://go.dev/cl/868107                                 
                        │      │                  https://go.dev/cl/868481                                 
                        │      │                  https://go.dev/cl/868821                                 
                        │      │                  https://go.dev/issue/82948                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7052                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.54Z 
                        │      ╰ LastModifiedDate: 2026-12-10T22:21:08.54Z 
                        ├ [15] ╭ VulnerabilityID : CVE-2026-97048 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7037
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.4 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.4 
                        │      │                  ╰ UID : 1982482bddfd2084 
                        │      ├ InstalledVersion: v1.27.4 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97048 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:d033d661b416ebaac252e1552047498a509332b4b9e4873c11c7c
                        │      │                   8489fec9244 
                        │      ├ Title           : A maliciously-crafted Content-Type or Content-Disposition
                        │      │                   header could ... 
                        │      ├ Description     : A maliciously-crafted Content-Type or Content-Disposition
                        │      │                   header could cause excessive allocations in parsing, by
                        │      │                   including large numbers of unused RFC 2231 continuation
                        │      │                   parameters. This affects net/http.Request form parsing,
                        │      │                   net/http/httputil.ReverseProxy, and mime/multipart.Reader.[
                        │      │                   m 
                        │      ├ Severity        : UNKNOWN 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://go.dev/cl/870223                                 
                        │      │                  https://go.dev/issue/83243                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7037                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.653Z 
                        │      ╰ LastModifiedDate: 2026-12-10T22:21:08.653Z 
                        ├ [16] ╭ VulnerabilityID : CVE-2026-97049 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7039
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.4 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.4 
                        │      │                  ╰ UID : 1982482bddfd2084 
                        │      ├ InstalledVersion: v1.27.4 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97049 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:e8f3577ba66a77f54b5d16601b8ede8a14ae5d4fbe23c212b26fb
                        │      │                   cdbbd059f14 
                        │      ├ Title           : A Content-Disposition header containing a small field and/or
                        │      │                    file name ... 
                        │      ├ Description     : A Content-Disposition header containing a small field and/or
                        │      │                    file name in a long header value (filled with spaces or
                        │      │                   other parameters) pinned the entire header in memory while
                        │      │                   only counting the field and file name against parsing
                        │      │                   limits. 
                        │      ├ Severity        : UNKNOWN 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://go.dev/cl/870224                                 
                        │      │                  https://go.dev/issue/83244                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7039                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.75Z 
                        │      ╰ LastModifiedDate: 2026-12-10T22:21:08.75Z 
                        ├ [17] ╭ VulnerabilityID : CVE-2026-97050 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7038
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.4 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.4 
                        │      │                  ╰ UID : 1982482bddfd2084 
                        │      ├ InstalledVersion: v1.27.4 
                        │      ├ FixedVersion    : 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                        │      │                  │         883ced9046be766bc4dc 
                        │      │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                        │      │                            d4a18e5caca59df2ec1d 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97050 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:622f13fc65a0f62da1cb7f1f43ee3ce5aa5f50d235d7457a78833
                        │      │                   2e9ea83224e 
                        │      ├ Title           : When using the ReportErrorsWithLegacySemantics(true) option
                        │      │                   (always se ... 
                        │      ├ Description     : When using the ReportErrorsWithLegacySemantics(true) option
                        │      │                   (always set by encoding/json, off by default in
                        │      │                   encoding/json/v2), a malicious input could cause decoding to
                        │      │                    construct a large number of error values, leading to CPU
                        │      │                   and/or memory consumption disproportionate to the input
                        │      │                   size. 
                        │      ├ Severity        : UNKNOWN 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://go.dev/cl/870225                                 
                        │      │                  https://go.dev/cl/871243                                 
                        │      │                  https://go.dev/issue/83251                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7038                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.867Z 
                        │      ╰ LastModifiedDate: 2026-12-10T22:21:08.867Z 
                        ╰ [18] ╭ VulnerabilityID : CVE-2026-97053 
                               ├ VendorIDs                    
                               │                  ────────────
                               │                  GO-2026-7049
                               │                  
                               ├ PkgID           : stdlib@v1.27.4 
                               ├ PkgName         : stdlib 
                               ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.4 
                               │                  ╰ UID : 1982482bddfd2084 
                               ├ InstalledVersion: v1.27.4 
                               ├ FixedVersion    : 1.26.12, 1.27.5 
                               ├ Status          : fixed 
                               ├ Layer            ╭ Digest: sha256:0b3f9a1e11190f7de76ec0f42d5ed7638e4f1efbbb96
                               │                  │         883ced9046be766bc4dc 
                               │                  ╰ DiffID: sha256:1cd4aaf240f27187b05e9a99da1ffa4525eed3a8d47b
                               │                            d4a18e5caca59df2ec1d 
                               ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97053 
                               ├ DataSource       ╭ ID  : govulndb 
                               │                  ├ Name: The Go Vulnerability Database 
                               │                  ╰ URL : https://pkg.go.dev/vuln/ 
                               ├ Fingerprint     : sha256:277c33e910a842446a8087f9560e93db7595e842849b8987a68d8
                               │                   35bd336fdde 
                               ├ Title           : Under certain circumstances, an HTTPS proxy could observe
                               │                   the content  ... 
                               ├ Description     : Under certain circumstances, an HTTPS proxy could observe
                               │                   the content of HTTPS requests sent by a net/http client. If
                               │                   the client is configured to use an https:// proxy, and the
                               │                   client sends an unencrypted HTTP request to some target host
                               │                    via the proxy, the encrypted connection to the proxy was
                               │                   improperly placed in the client connection pool under the
                               │                   address of the target host. A subsequent encrypted HTTPS
                               │                   request to that target would then be sent directly to the
                               │                   proxy. 
                               ├ Severity        : UNKNOWN 
                               ├ References                                                                
                               │                  ─────────────────────────────────────────────────────────
                               │                  https://go.dev/cl/865664                                 
                               │                  https://go.dev/cl/865947                                 
                               │                  https://go.dev/cl/867325                                 
                               │                  https://go.dev/issue/83349                               
                               │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                               │                  https://pkg.go.dev/vuln/GO-2026-7049                     
                               │                  
                               ├ PublishedDate   : 2026-12-10T22:21:08.98Z 
                               ╰ LastModifiedDate: 2026-12-10T22:21:08.98Z 
```
