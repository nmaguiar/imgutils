```yaml
╭ [0] ╭ Target: nmaguiar/imgutils:lite (alpine 3.25.0_alpha20260805) 
│     ├ Class : os-pkgs 
│     ╰ Type  : alpine 
╰ [1] ╭ Target         : usr/bin/crictl 
      ├ Class          : lang-pkgs 
      ├ Type           : gobinary 
      ├ Packages        
      ╰ Vulnerabilities ╭ [0]  ╭ VulnerabilityID : CVE-2026-162188 
                        │      ├ VendorIDs                           
                        │      │                  ───────────────────
                        │      │                  GHSA-49pp-h3pg-v763
                        │      │                  
                        │      ├ PkgID           : go.opentelemetry.io/otel/exporters/otlp/otlptrace@v1.46.0 
                        │      ├ PkgName         : go.opentelemetry.io/otel/exporters/otlp/otlptrace 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/go.opentelemetry.io/otel/exporters/otlp/ot
                        │      │                  │       lptrace@v1.46.0 
                        │      │                  ╰ UID : 5eefdbf9fcc6eda7 
                        │      ├ InstalledVersion: v1.46.0 
                        │      ├ FixedVersion    : 1.48.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-162188 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:da4f239cdd93c05250369f9ae5beae9b33af64883b815833c9a67
                        │      │                   466d8be0108 
                        │      ├ Title           : OpenTelemetry-Go: Malformed HTTP input can cause loss of
                        │      │                   unrelated spans in an OTLP export batch 
                        │      ├ Description     : OpenTelemetry-Go is the Go implementation of OpenTelemetry.
                        │      │                   Prior to stable exporter version 1.48.0 and log exporter
                        │      │                   version 0.24.0, OTLP trace, metric, and log conversion code
                        │      │                   can place invalid UTF-8 strings into protobuf string fields
                        │      │                   without normalization. In a network-facing trace
                        │      │                   configuration, unauthenticated request metadata such as
                        │      │                   User-Agent can supply malformed bytes through OpenTelemetry
                        │      │                   HTTP instrumentation, and the trace converter writes the
                        │      │                   value to AnyValue.StringValue before proto.Marshal validates
                        │      │                    it. Corresponding raw-string conversions expose the same
                        │      │                   serialization mechanism for metric and log data. A single
                        │      │                   malformed value causes marshaling of the entire request to
                        │      │                   fail, so the BatchSpanProcessor discards clean spans sharing
                        │      │                    the batch and repeated malformed requests can cause
                        │      │                   continuing telemetry loss. The confirmed impact is loss of
                        │      │                   affected export batches; application requests continue,
                        │      │                   later clean batches can succeed, and no collector compromise
                        │      │                    or data disclosure is established. This issue is fixed in
                        │      │                   stable exporter version 1.48.0 and log exporter version
                        │      │                   0.24.0. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-176
                        │      │                  
                        │      ├ VendorSeverity   ─ ghsa: 2 
                        │      ├ CVSS             ─ ghsa ╭ V40Vector: CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI
                        │      │                         │            :N/VA:L/SC:N/SI:N/SA:N 
                        │      │                         ╰ V40Score : 6.9 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://github.com/open-telemetry/opentelemetry-go           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/commit/273
                        │      │                  e786fe2aae64cda7146a280a780677d53fb46                        
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/pull/9588 
                        │      │                                                                               
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlplog/otlploggrpc/v0.24.0                
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlptrace/otlptracehttp/v1.48.0            
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/v1.48.0                                                   
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/security/a
                        │      │                  dvisories/GHSA-49pp-h3pg-v763                                
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-162188             
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-29T21:18:46.353Z 
                        │      ╰ LastModifiedDate: 2026-12-29T23:18:18.903Z 
                        ├ [1]  ╭ VulnerabilityID : CVE-2026-162186 
                        │      ├ VendorIDs                           
                        │      │                  ───────────────────
                        │      │                  GHSA-fjhj-hvgg-j937
                        │      │                  
                        │      ├ PkgID           : go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptraceg
                        │      │                   rpc@v1.46.0 
                        │      ├ PkgName         : go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptraceg
                        │      │                   rpc 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/go.opentelemetry.io/otel/exporters/otlp/ot
                        │      │                  │       lptrace/otlptracegrpc@v1.46.0 
                        │      │                  ╰ UID : bf4c2c174f871188 
                        │      ├ InstalledVersion: v1.46.0 
                        │      ├ FixedVersion    : 1.48.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-162186 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:effa56ed0ebd123571263d8283054b5ca84f1b6ff4a269e2269ce
                        │      │                   d56bc16cc87 
                        │      ├ Title           : OpenTelemetry-Go: OTLP retry budget bypass on saturated
                        │      │                   throttle can block exports 
                        │      ├ Description     : OpenTelemetry-Go is the Go implementation of OpenTelemetry.
                        │      │                   Prior to 1.48.0, the shared OTLP retry loop generated from
                        │      │                   internal/shared/otlp/retry/retry.go.tmpl can overflow when
                        │      │                   adding an elapsed duration to a collector-supplied throttle
                        │      │                   delay while enforcing RetryConfig.MaxElapsedTime. A
                        │      │                   retryable HTTP response with an oversized parseable
                        │      │                   Retry-After value, a sufficiently distant HTTP date, or an
                        │      │                   equivalent gRPC RetryInfo.RetryDelay value can saturate the
                        │      │                   duration to math.MaxInt64, make the addition wrap negative,
                        │      │                   and bypass the retry-budget rejection. In a synchronous
                        │      │                   trace exporter configured with sdk/trace.WithSyncer and
                        │      │                   without a caller or exporter deadline, the resulting timer
                        │      │                   can block span.End(), later callers waiting on the processor
                        │      │                    mutex, and provider shutdown. The attacker must control a
                        │      │                   retryable response from the configured collector or an
                        │      │                   intermediary; arbitrary telemetry input alone does not reach
                        │      │                    the flaw, and default batch or exporter deadlines limit
                        │      │                   several configurations. This issue is fixed for current
                        │      │                   stable exporters in version 1.48.0 and current log exporters
                        │      │                    in version 0.24.0. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-190
                        │      │                  
                        │      ├ VendorSeverity   ─ ghsa: 2 
                        │      ├ CVSS             ─ ghsa ╭ V40Vector: CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI
                        │      │                         │            :N/VA:L/SC:N/SI:N/SA:N 
                        │      │                         ╰ V40Score : 6.9 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://github.com/open-telemetry/opentelemetry-go           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/commit/46c
                        │      │                  b0502fa0e4f7f3ace44d9f6bea9f0f24b402c                        
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/issues/878
                        │      │                  1                                                            
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/pull/9632 
                        │      │                                                                               
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlplog/otlploggrpc/v0.24.0                
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlptrace/otlptracehttp/v1.48.0            
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/v1.48.0                                                   
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/security/a
                        │      │                  dvisories/GHSA-fjhj-hvgg-j937                                
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-162186             
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-29T21:18:46.2Z 
                        │      ╰ LastModifiedDate: 2026-12-29T21:18:46.2Z 
                        ├ [2]  ╭ VulnerabilityID : CVE-2026-162188 
                        │      ├ VendorIDs                           
                        │      │                  ───────────────────
                        │      │                  GHSA-49pp-h3pg-v763
                        │      │                  
                        │      ├ PkgID           : go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptraceg
                        │      │                   rpc@v1.46.0 
                        │      ├ PkgName         : go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptraceg
                        │      │                   rpc 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/go.opentelemetry.io/otel/exporters/otlp/ot
                        │      │                  │       lptrace/otlptracegrpc@v1.46.0 
                        │      │                  ╰ UID : bf4c2c174f871188 
                        │      ├ InstalledVersion: v1.46.0 
                        │      ├ FixedVersion    : 1.48.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-162188 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:e4ef2e5cb68f53be7db4d8a1f0f42510da60e43e15551ddd16435
                        │      │                   bed83325485 
                        │      ├ Title           : OpenTelemetry-Go: Malformed HTTP input can cause loss of
                        │      │                   unrelated spans in an OTLP export batch 
                        │      ├ Description     : OpenTelemetry-Go is the Go implementation of OpenTelemetry.
                        │      │                   Prior to stable exporter version 1.48.0 and log exporter
                        │      │                   version 0.24.0, OTLP trace, metric, and log conversion code
                        │      │                   can place invalid UTF-8 strings into protobuf string fields
                        │      │                   without normalization. In a network-facing trace
                        │      │                   configuration, unauthenticated request metadata such as
                        │      │                   User-Agent can supply malformed bytes through OpenTelemetry
                        │      │                   HTTP instrumentation, and the trace converter writes the
                        │      │                   value to AnyValue.StringValue before proto.Marshal validates
                        │      │                    it. Corresponding raw-string conversions expose the same
                        │      │                   serialization mechanism for metric and log data. A single
                        │      │                   malformed value causes marshaling of the entire request to
                        │      │                   fail, so the BatchSpanProcessor discards clean spans sharing
                        │      │                    the batch and repeated malformed requests can cause
                        │      │                   continuing telemetry loss. The confirmed impact is loss of
                        │      │                   affected export batches; application requests continue,
                        │      │                   later clean batches can succeed, and no collector compromise
                        │      │                    or data disclosure is established. This issue is fixed in
                        │      │                   stable exporter version 1.48.0 and log exporter version
                        │      │                   0.24.0. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-176
                        │      │                  
                        │      ├ VendorSeverity   ─ ghsa: 2 
                        │      ├ CVSS             ─ ghsa ╭ V40Vector: CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI
                        │      │                         │            :N/VA:L/SC:N/SI:N/SA:N 
                        │      │                         ╰ V40Score : 6.9 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://github.com/open-telemetry/opentelemetry-go           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/commit/273
                        │      │                  e786fe2aae64cda7146a280a780677d53fb46                        
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/pull/9588 
                        │      │                                                                               
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlplog/otlploggrpc/v0.24.0                
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlptrace/otlptracehttp/v1.48.0            
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/v1.48.0                                                   
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/security/a
                        │      │                  dvisories/GHSA-49pp-h3pg-v763                                
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-162188             
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-29T21:18:46.353Z 
                        │      ╰ LastModifiedDate: 2026-12-29T23:18:18.903Z 
                        ├ [3]  ╭ VulnerabilityID : CVE-2026-162195 
                        │      ├ VendorIDs                           
                        │      │                  ───────────────────
                        │      │                  GHSA-g3pw-h497-xqr9
                        │      │                  
                        │      ├ PkgID           : go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptraceg
                        │      │                   rpc@v1.46.0 
                        │      ├ PkgName         : go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptraceg
                        │      │                   rpc 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/go.opentelemetry.io/otel/exporters/otlp/ot
                        │      │                  │       lptrace/otlptracegrpc@v1.46.0 
                        │      │                  ╰ UID : bf4c2c174f871188 
                        │      ├ InstalledVersion: v1.46.0 
                        │      ├ FixedVersion    : 1.48.0 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-162195 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:f97a1157c9e03f9999fdaf1cc8674dc6e3e7715c6fe61789103c2
                        │      │                   e47239c4507 
                        │      ├ Title           : OpenTelemetry Go: Malformed OTLP exporter headers can
                        │      │                   disclose credentials in application logs 
                        │      ├ Description     : OpenTelemetry-Go is the Go implementation of OpenTelemetry.
                        │      │                   From 0.34.0 until 1.48.0, malformed
                        │      │                   OTEL_EXPORTER_OTLP_HEADERS or signal-specific
                        │      │                   OTEL_EXPORTER_OTLP_LOGS_HEADERS,
                        │      │                   OTEL_EXPORTER_OTLP_METRICS_HEADERS, and
                        │      │                   OTEL_EXPORTER_OTLP_TRACES_HEADERS settings can expose
                        │      │                   credential values through exporter configuration errors. The
                        │      │                    otlploggrpc and otlploghttp exporters can include the
                        │      │                   entire raw header setting, while the metric and trace
                        │      │                   exporters can include the malformed fragment, and the
                        │      │                   default OpenTelemetry error handler writes the error to
                        │      │                   stderr. Exploitation requires a malformed credential-bearing
                        │      │                    setting and an actor who can read application output but
                        │      │                   cannot otherwise read configuration or secrets; OTLP traffic
                        │      │                    and telemetry input have not been shown to reach this
                        │      │                   parser. This issue is fixed in log exporter version 0.24.0
                        │      │                   and stable exporter version 1.48.0. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-200
                        │      │                  CWE-532
                        │      │                  
                        │      ├ VendorSeverity   ─ ghsa: 2 
                        │      ├ CVSS             ─ ghsa ╭ V40Vector: CVSS:4.0/AV:L/AC:L/AT:P/PR:L/UI:N/VC:H/VI
                        │      │                         │            :N/VA:N/SC:N/SI:N/SA:N 
                        │      │                         ╰ V40Score : 5.7 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://github.com/open-telemetry/opentelemetry-go           
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/commit/b7e
                        │      │                  b9521bbb09c92d7595c3c3dde1eb7f9c38ce2                        
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlplog/otlploggrpc/v0.24.0                
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/exporters/otlp/otlptrace/otlptracehttp/v1.48.0            
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/releases/t
                        │      │                  ag/v1.48.0                                                   
                        │      │                  https://github.com/open-telemetry/opentelemetry-go/security/a
                        │      │                  dvisories/GHSA-g3pw-h497-xqr9                                
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-162195             
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-29T21:18:46.683Z 
                        │      ╰ LastModifiedDate: 2026-12-29T21:18:46.683Z 
                        ├ [4]  ╭ VulnerabilityID : CVE-2026-128085 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-128085 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:d8b898ff7e17adec30b840664e44549111658dc7bfb1e68e34894
                        │      │                   7ee2a10b92e 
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
                        │      ╰ LastModifiedDate: 2026-12-18T21:55:18.98Z 
                        ├ [5]  ╭ VulnerabilityID : CVE-2026-128085 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ SeveritySource  : ghsa 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-128085 
                        │      ├ DataSource       ╭ ID  : ghsa 
                        │      │                  ├ Name: GitHub Security Advisory Go 
                        │      │                  ╰ URL : https://github.com/advisories?query=type%3Areviewed+e
                        │      │                          cosystem%3Ago 
                        │      ├ Fingerprint     : sha256:1a8dde19cf833bc74da96e79e55f1a07cf87818c1dd3a8dd80269
                        │      │                   d295a372701 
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
                        │      ╰ LastModifiedDate: 2026-12-18T21:55:18.98Z 
                        ├ [6]  ╭ VulnerabilityID : CVE-2026-56864 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-56864 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:84ef89ae44cd66f45d548ab00bfbc4e818a1a41612aa1c0485f80
                        │      │                   8fb4a04b2a4 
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
                        ├ [7]  ╭ VulnerabilityID : CVE-2026-56865 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-56865 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:ce4da69fd7c6750ce1c7080ee01445c9eb6b4f806421b0fca3f9f
                        │      │                   47af29ea500 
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
                        ├ [8]  ╭ VulnerabilityID : CVE-2026-78661 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78661 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:ba17af41d9ea0d7cb3c46da46847d1b03acc3e45f94632da0e180
                        │      │                   0d9effb8bb3 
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
                        ├ [9]  ╭ VulnerabilityID : CVE-2026-78669 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78669 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:40cada3277eb7b8d7a01dde657d7eaf1c3a14a7470bbd70f294b0
                        │      │                   0e25fa0f67b 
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
                        │      │                  https://access.redhat.com/errata/RHSA-2026:98479              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:98617              
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-78669         
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-78669                
                        │      │                  https://bugzilla.redhat.com/2484207                           
                        │      │                  https://bugzilla.redhat.com/2515815                           
                        │      │                  https://bugzilla.redhat.com/2515820                           
                        │      │                  https://bugzilla.redhat.com/2515839                           
                        │      │                  https://bugzilla.redhat.com/2548344                           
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
                        │      │                  https://errata.almalinux.org/10/ALSA-2026-98617.html          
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
                        ├ [10] ╭ VulnerabilityID : CVE-2026-97044 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97044 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:8425d01b1c63b22abd4023cfa38f1c674734c89633c3b873b62fd
                        │      │                   fb478b33480 
                        │      ├ Title           : net/http: golang: golang: Denial of Service via unrestricted
                        │      │                    DNS label length in Unicode hostname conversion 
                        │      ├ Description     : Conversion of Unicode hostnames to ASCII did not limit the
                        │      │                   maximum size of DNS labels, resulting in potential excessive
                        │      │                    CPU consumption while processing a long, invalid hostname.
                        │      │                   IDNA processing now checks the length of labels for validity
                        │      │                    before conversion. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-770
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon     : 3 
                        │      │                  ├ azure      : 3 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ├ oracle-oval: 3 
                        │      │                  ╰ redhat     : 3 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                  │         │           N/A:H 
                        │      │                  │         ╰ V3Score : 7.5 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-97044    
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97044           
                        │      │                  https://go.dev/cl/851666                                 
                        │      │                  https://go.dev/cl/851765                                 
                        │      │                  https://go.dev/cl/868821                                 
                        │      │                  https://go.dev/cl/868822                                 
                        │      │                  https://go.dev/issue/82374                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97044.html         
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121178.html    
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97044          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7051                     
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-97044          
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.41Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ├ [11] ╭ VulnerabilityID : CVE-2026-78659 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78659 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:60f4379f269484f3426d9a0657446d520d042fec4c36bc5913b47
                        │      │                   935ebda71a3 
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
                        │      │                  ├ oracle-oval: 3 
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
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86093              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86196              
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
                        │      │                  https://errata.almalinux.org/10/ALSA-2026-86093.html          
                        │      │                  https://errata.rockylinux.org/RLSA-2026:86196                 
                        │      │                  https://github.com/golang/go/issues/81857                     
                        │      │                  https://go.dev/cl/847185                                      
                        │      │                  https://go.dev/cl/847314                                      
                        │      │                  https://go.dev/issue/81857                                    
                        │      │                  https://groups.google.com/g/golang-announce/c/U2fTuyDJznI     
                        │      │                  https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs     
                        │      │                  https://linux.oracle.com/cve/CVE-2026-78659.html              
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-119834.html         
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-78659               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6603                          
                        │      │                  https://ubuntu.com/security/notices/USN-8935-1                
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-78659               
                        │      │                  https://www.openwall.com/lists/oss-security/2026/10/08/9      
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-08T23:17:03.27Z 
                        │      ╰ LastModifiedDate: 2026-10-09T16:35:35.9Z 
                        ├ [12] ╭ VulnerabilityID : CVE-2026-78660 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78660 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:d8229a33c2c757d2d42b782e418be07b4030ef88d453557082554
                        │      │                   79288357b52 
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
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86093              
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
                        │      │                  https://errata.almalinux.org/10/ALSA-2026-86093.html          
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
                        ├ [13] ╭ VulnerabilityID : CVE-2026-78663 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-78663 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:016a360fb677543c899008cd4e24c07106586814bc651411f8fbf
                        │      │                   45e831de38f 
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
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86093              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86196              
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
                        │      │                  https://errata.almalinux.org/10/ALSA-2026-86093.html          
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
                        ├ [14] ╭ VulnerabilityID : CVE-2026-97032 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97032 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:02352f226e06794446d83b3ca3ed0112e2c6d7e5381020600136d
                        │      │                   3cd2aa38609 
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
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86093             
                        │      │                  https://access.redhat.com/errata/RHSA-2026:86196             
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
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-11194
                        │      │                  3                                                            
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-56866
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78659
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78660
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78663
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78667
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-78669
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94439
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94440
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94444
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94447
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-94448
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97030
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97031
                        │      │                                                                               
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97032
                        │      │                                                                               
                        │      │                  https://errata.almalinux.org/10/ALSA-2026-86093.html         
                        │      │                                                                               
                        │      │                  https://errata.rockylinux.org/RLSA-2026:86196                
                        │      │                                                                               
                        │      │                  https://github.com/golang/go/issues/81867                    
                        │      │                                                                               
                        │      │                  https://github.com/golang/net/commit/18ece0ce30bc35fa81fe7202
                        │      │                  8bf309bb3ff3f4a5                                             
                        │      │                  https://go.dev/cl/847188                                     
                        │      │                                                                               
                        │      │                  https://go.dev/cl/847313                                     
                        │      │                                                                               
                        │      │                  https://go.dev/issue/81867                                   
                        │      │                                                                               
                        │      │                  https://groups.google.com/g/golang-announce/c/U2fTuyDJznI    
                        │      │                                                                               
                        │      │                  https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs    
                        │      │                                                                               
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97032              
                        │      │                                                                               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6617                         
                        │      │                                                                               
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-97032              
                        │      │                                                                               
                        │      │                  https://www.openwall.com/lists/oss-security/2026/10/08/9     
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-08T23:17:06.213Z 
                        │      ╰ LastModifiedDate: 2026-10-15T16:18:24.967Z 
                        ├ [15] ╭ VulnerabilityID : CVE-2026-97045 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97045 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:7bf71425d1a387c2563ee6a2a6a2a12dcb910558be8d2306f66c2
                        │      │                   d80b6f920fb 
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
                        ├ [16] ╭ VulnerabilityID : CVE-2026-97047 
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
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97047 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:2000acd6c1e3ea3f849b342f00961ebe175f7b3e6a6ee545e4c00
                        │      │                   ad745a3103a 
                        │      ├ Title           : A malicious backend returning a very large number of
                        │      │                   trailers could ca ... 
                        │      ├ Description     : A malicious backend returning a very large number of
                        │      │                   trailers could cause excessive consumption in ReverseProxy,
                        │      │                   due to inefficient trailer deduplication in the net/http
                        │      │                   server. The server now handles deduplication of large
                        │      │                   numbers of trailers more efficiently. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-407
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon     : 3 
                        │      │                  ├ azure      : 2 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ├ oracle-oval: 3 
                        │      │                  ╰ ubuntu     : 2 
                        │      ├ CVSS             ─ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97047               
                        │      │                  https://github.com/golang/go/issues/82948                    
                        │      │                  https://github.com/golang/net/commit/b0d03812f6bfadbe84b13904
                        │      │                  075ed846bc851f4d%20%28v0.64.0%29                             
                        │      │                  https://go.dev/cl/862201                                     
                        │      │                                                                               
                        │      │                  https://go.dev/cl/868107                                     
                        │      │                                                                               
                        │      │                  https://go.dev/cl/868481                                     
                        │      │                                                                               
                        │      │                  https://go.dev/cl/868821                                     
                        │      │                                                                               
                        │      │                  https://go.dev/issue/82948                                   
                        │      │                                                                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI    
                        │      │                                                                               
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97047.html             
                        │      │                                                                               
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121178.html        
                        │      │                                                                               
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97047              
                        │      │                                                                               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7052                         
                        │      │                                                                               
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-97047              
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.54Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ├ [17] ╭ VulnerabilityID : CVE-2026-111943 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-6809
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.2 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                        │      │                  ╰ UID : 38121e7bcfd4b28 
                        │      ├ InstalledVersion: v1.27.2 
                        │      ├ FixedVersion    : 1.26.10, 1.27.3 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-111943 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:813604d536c18022e5ebbe7d1188eef4afdf0d9d39569d2ac5b1b
                        │      │                   ce8482356b8 
                        │      ├ Title           : crypto/x509: golang: crypto/x509: Man-in-the-middle attacks
                        │      │                   via untrusted intermediate certificates 
                        │      ├ Description     : On most platforms, Go uses the given system root
                        │      │                   certificates. However, in some narrower cases, the system
                        │      │                   trust stores may not be updated without further action. To
                        │      │                   defend against the narrower set of cases that may remain
                        │      │                   affected, a denylist was added in crypto/x509 to return an
                        │      │                   error when calling Verify with any of the known intermediate
                        │      │                    certificates that are no longer considered to be
                        │      │                   trustworthy. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-299
                        │      │                  
                        │      ├ VendorSeverity   ╭ alma       : 3 
                        │      │                  ├ amazon     : 3 
                        │      │                  ├ bitnami    : 2 
                        │      │                  ├ oracle-oval: 3 
                        │      │                  ├ photon     : 2 
                        │      │                  ├ redhat     : 3 
                        │      │                  ╰ rocky      : 3 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:
                        │      │                  │         │           H/A:N 
                        │      │                  │         ╰ V3Score : 6.8 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:
                        │      │                            │           H/A:N 
                        │      │                            ╰ V3Score : 6.8 
                        │      ├ References                                                                     
                        │      │                  ──────────────────────────────────────────────────────────────
                        │      │                  http://www.openwall.com/lists/oss-security/2026/10/20/29      
                        │      │                  https://access.redhat.com/errata/RHSA-2026:98539              
                        │      │                  https://access.redhat.com/errata/RHSA-2026:98610              
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-111943        
                        │      │                  https://bugzilla.redhat.com/2515815                           
                        │      │                  https://bugzilla.redhat.com/2515827                           
                        │      │                  https://bugzilla.redhat.com/2515839                           
                        │      │                  https://bugzilla.redhat.com/2548334                           
                        │      │                  https://bugzilla.redhat.com/2548336                           
                        │      │                  https://bugzilla.redhat.com/2548341                           
                        │      │                  https://bugzilla.redhat.com/2556068                           
                        │      │                  https://bugzilla.redhat.com/show_bug.cgi?id=2556068           
                        │      │                  https://creativecommons.org/licenses/by/4.0/                  
                        │      │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-111943
                        │      │                  https://errata.almalinux.org/10/ALSA-2026-98610.html          
                        │      │                  https://errata.rockylinux.org/RLSA-2026:98539                 
                        │      │                  https://github.com/golang/go/issues/82345                     
                        │      │                  https://go.dev/cl/851047                                      
                        │      │                  https://go.dev/issue/82345                                    
                        │      │                  https://groups.google.com/g/golang-announce/c/66pojueaQek     
                        │      │                  https://groups.google.com/g/golang-nuts/c/K22sG2AYnKU         
                        │      │                  https://linux.oracle.com/cve/CVE-2026-111943.html             
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-99613.html          
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-111943              
                        │      │                  https://pkg.go.dev/vuln/GO-2026-6809                          
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-111943              
                        │      │                  
                        │      ├ PublishedDate   : 2026-10-21T01:17:20.797Z 
                        │      ╰ LastModifiedDate: 2026-10-30T13:18:28.74Z 
                        ├ [18] ╭ VulnerabilityID : CVE-2026-97044 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7051
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.2 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                        │      │                  ╰ UID : 38121e7bcfd4b28 
                        │      ├ InstalledVersion: v1.27.2 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97044 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:1b9fbf4af93da00514b50ff57f1657e65cc058dd13d73d735de44
                        │      │                   4996bbab497 
                        │      ├ Title           : net/http: golang: golang: Denial of Service via unrestricted
                        │      │                    DNS label length in Unicode hostname conversion 
                        │      ├ Description     : Conversion of Unicode hostnames to ASCII did not limit the
                        │      │                   maximum size of DNS labels, resulting in potential excessive
                        │      │                    CPU consumption while processing a long, invalid hostname.
                        │      │                   IDNA processing now checks the length of labels for validity
                        │      │                    before conversion. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-770
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon     : 3 
                        │      │                  ├ azure      : 3 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ├ oracle-oval: 3 
                        │      │                  ╰ redhat     : 3 
                        │      ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                  │         │           N/A:H 
                        │      │                  │         ╰ V3Score : 7.5 
                        │      │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://access.redhat.com/security/cve/CVE-2026-97044    
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97044           
                        │      │                  https://go.dev/cl/851666                                 
                        │      │                  https://go.dev/cl/851765                                 
                        │      │                  https://go.dev/cl/868821                                 
                        │      │                  https://go.dev/cl/868822                                 
                        │      │                  https://go.dev/issue/82374                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97044.html         
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121178.html    
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97044          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7051                     
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-97044          
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.41Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ├ [19] ╭ VulnerabilityID : CVE-2026-97048 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7037
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.2 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                        │      │                  ╰ UID : 38121e7bcfd4b28 
                        │      ├ InstalledVersion: v1.27.2 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97048 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:d1721c713e656dbb01e14b076dd3c104d7115a8d318b642bc68d2
                        │      │                   138ad9a7e8e 
                        │      ├ Title           : A maliciously-crafted Content-Type or Content-Disposition
                        │      │                   header could ... 
                        │      ├ Description     : A maliciously-crafted Content-Type or Content-Disposition
                        │      │                   header could cause excessive allocations in parsing, by
                        │      │                   including large numbers of unused RFC 2231 continuation
                        │      │                   parameters. This affects net/http.Request form parsing,
                        │      │                   net/http/httputil.ReverseProxy, and mime/multipart.Reader.[
                        │      │                   m 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                   
                        │      │                  ────────
                        │      │                  CWE-1325
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon     : 3 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ╰ oracle-oval: 3 
                        │      ├ CVSS             ─ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://go.dev/cl/870223                                 
                        │      │                  https://go.dev/issue/83243                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97048.html         
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121178.html    
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97048          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7037                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.653Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ├ [20] ╭ VulnerabilityID : CVE-2026-97049 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7039
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.2 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                        │      │                  ╰ UID : 38121e7bcfd4b28 
                        │      ├ InstalledVersion: v1.27.2 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97049 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:92139d630b6f2572ffea644ae23c1e90cbe40d6d7b5ef9b3b69c8
                        │      │                   b37315b6229 
                        │      ├ Title           : A Content-Disposition header containing a small field and/or
                        │      │                    file name ... 
                        │      ├ Description     : A Content-Disposition header containing a small field and/or
                        │      │                    file name in a long header value (filled with spaces or
                        │      │                   other parameters) pinned the entire header in memory while
                        │      │                   only counting the field and file name against parsing
                        │      │                   limits. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-401
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon     : 3 
                        │      │                  ├ bitnami    : 2 
                        │      │                  ╰ oracle-oval: 3 
                        │      ├ CVSS             ─ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 5.9 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://go.dev/cl/870224                                 
                        │      │                  https://go.dev/issue/83244                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97049.html         
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121178.html    
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97049          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7039                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.75Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ├ [21] ╭ VulnerabilityID : CVE-2026-97050 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7038
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.2 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                        │      │                  ╰ UID : 38121e7bcfd4b28 
                        │      ├ InstalledVersion: v1.27.2 
                        │      ├ FixedVersion    : 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97050 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:1f196a0536ba9b813d5dee91d00cf8eebdb4b2d1f3c988cd60207
                        │      │                   913c2ebd385 
                        │      ├ Title           : When using the ReportErrorsWithLegacySemantics(true) option
                        │      │                   (always se ... 
                        │      ├ Description     : When using the ReportErrorsWithLegacySemantics(true) option
                        │      │                   (always set by encoding/json, off by default in
                        │      │                   encoding/json/v2), a malicious input could cause decoding to
                        │      │                    construct a large number of error values, leading to CPU
                        │      │                   and/or memory consumption disproportionate to the input
                        │      │                   size. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-405
                        │      │                  
                        │      ├ VendorSeverity   ╭ bitnami    : 3 
                        │      │                  ╰ oracle-oval: 3 
                        │      ├ CVSS             ─ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://go.dev/cl/870225                                 
                        │      │                  https://go.dev/cl/871243                                 
                        │      │                  https://go.dev/issue/83251                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97050.html         
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121666.html    
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97050          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7038                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.867Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ├ [22] ╭ VulnerabilityID : CVE-2026-97053 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7049
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.2 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                        │      │                  ╰ UID : 38121e7bcfd4b28 
                        │      ├ InstalledVersion: v1.27.2 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97053 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:046ac5c7b44a6be581d6d8ec78e1a1eb649b4ea8bb0c733fd4d3d
                        │      │                   3f3febe334f 
                        │      ├ Title           : Under certain circumstances, an HTTPS proxy could observe
                        │      │                   the content  ... 
                        │      ├ Description     : Under certain circumstances, an HTTPS proxy could observe
                        │      │                   the content of HTTPS requests sent by a net/http client. If
                        │      │                   the client is configured to use an https:// proxy, and the
                        │      │                   client sends an unencrypted HTTP request to some target host
                        │      │                    via the proxy, the encrypted connection to the proxy was
                        │      │                   improperly placed in the client connection pool under the
                        │      │                   address of the target host. A subsequent encrypted HTTPS
                        │      │                   request to that target would then be sent directly to the
                        │      │                   proxy. 
                        │      ├ Severity        : HIGH 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-923
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon     : 3 
                        │      │                  ├ bitnami    : 1 
                        │      │                  ╰ oracle-oval: 3 
                        │      ├ CVSS             ─ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:
                        │      │                            │           N/A:N 
                        │      │                            ╰ V3Score : 3.7 
                        │      ├ References                                                                
                        │      │                  ─────────────────────────────────────────────────────────
                        │      │                  https://go.dev/cl/865664                                 
                        │      │                  https://go.dev/cl/865947                                 
                        │      │                  https://go.dev/cl/867325                                 
                        │      │                  https://go.dev/issue/83349                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97053.html         
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121178.html    
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97053          
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7049                     
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.98Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ├ [23] ╭ VulnerabilityID : CVE-2026-97047 
                        │      ├ VendorIDs                    
                        │      │                  ────────────
                        │      │                  GO-2026-7052
                        │      │                  
                        │      ├ PkgID           : stdlib@v1.27.2 
                        │      ├ PkgName         : stdlib 
                        │      ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                        │      │                  ╰ UID : 38121e7bcfd4b28 
                        │      ├ InstalledVersion: v1.27.2 
                        │      ├ FixedVersion    : 1.26.12, 1.27.5 
                        │      ├ Status          : fixed 
                        │      ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                        │      │                  │         8e4717755f4e4e2e6bac 
                        │      │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                        │      │                            9f8c9e609fb29f18b7f2 
                        │      ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97047 
                        │      ├ DataSource       ╭ ID  : govulndb 
                        │      │                  ├ Name: The Go Vulnerability Database 
                        │      │                  ╰ URL : https://pkg.go.dev/vuln/ 
                        │      ├ Fingerprint     : sha256:6140e4b98f1b851cf8c74ad411f145785f99e1c52eb65ba372b91
                        │      │                   ebe9c384766 
                        │      ├ Title           : A malicious backend returning a very large number of
                        │      │                   trailers could ca ... 
                        │      ├ Description     : A malicious backend returning a very large number of
                        │      │                   trailers could cause excessive consumption in ReverseProxy,
                        │      │                   due to inefficient trailer deduplication in the net/http
                        │      │                   server. The server now handles deduplication of large
                        │      │                   numbers of trailers more efficiently. 
                        │      ├ Severity        : MEDIUM 
                        │      ├ CweIDs                  
                        │      │                  ───────
                        │      │                  CWE-407
                        │      │                  
                        │      ├ VendorSeverity   ╭ amazon     : 3 
                        │      │                  ├ azure      : 2 
                        │      │                  ├ bitnami    : 3 
                        │      │                  ├ oracle-oval: 3 
                        │      │                  ╰ ubuntu     : 2 
                        │      ├ CVSS             ─ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:
                        │      │                            │           N/A:H 
                        │      │                            ╰ V3Score : 7.5 
                        │      ├ References                                                                    
                        │      │                  ─────────────────────────────────────────────────────────────
                        │      │                  https://advisory.echohq.com/cve/CVE-2026-97047               
                        │      │                  https://github.com/golang/go/issues/82948                    
                        │      │                  https://github.com/golang/net/commit/b0d03812f6bfadbe84b13904
                        │      │                  075ed846bc851f4d%20%28v0.64.0%29                             
                        │      │                  https://go.dev/cl/862201                                     
                        │      │                                                                               
                        │      │                  https://go.dev/cl/868107                                     
                        │      │                                                                               
                        │      │                  https://go.dev/cl/868481                                     
                        │      │                                                                               
                        │      │                  https://go.dev/cl/868821                                     
                        │      │                                                                               
                        │      │                  https://go.dev/issue/82948                                   
                        │      │                                                                               
                        │      │                  https://groups.google.com/g/golang-announce/c/m-SiZ8ZdQyI    
                        │      │                                                                               
                        │      │                  https://linux.oracle.com/cve/CVE-2026-97047.html             
                        │      │                                                                               
                        │      │                  https://linux.oracle.com/errata/ELSA-2026-121178.html        
                        │      │                                                                               
                        │      │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97047              
                        │      │                                                                               
                        │      │                  https://pkg.go.dev/vuln/GO-2026-7052                         
                        │      │                                                                               
                        │      │                  https://www.cve.org/CVERecord?id=CVE-2026-97047              
                        │      │                                                                               
                        │      │                  
                        │      ├ PublishedDate   : 2026-12-10T22:21:08.54Z 
                        │      ╰ LastModifiedDate: 2026-12-18T23:23:48.647Z 
                        ╰ [24] ╭ VulnerabilityID : CVE-2026-97054 
                               ├ VendorIDs                    
                               │                  ────────────
                               │                  GO-2026-6859
                               │                  
                               ├ PkgID           : stdlib@v1.27.2 
                               ├ PkgName         : stdlib 
                               ├ PkgIdentifier    ╭ PURL: pkg:golang/stdlib@v1.27.2 
                               │                  ╰ UID : 38121e7bcfd4b28 
                               ├ InstalledVersion: v1.27.2 
                               ├ FixedVersion    : 1.26.11, 1.27.4 
                               ├ Status          : fixed 
                               ├ Layer            ╭ Digest: sha256:83fc9b37dbcf555cb8ec96d30be069b85e30ae4db1b1
                               │                  │         8e4717755f4e4e2e6bac 
                               │                  ╰ DiffID: sha256:9c543b0bc74c77cce0e11076a232c21e59f4e5175d51
                               │                            9f8c9e609fb29f18b7f2 
                               ├ PrimaryURL      : https://avd.aquasec.com/nvd/cve-2026-97054 
                               ├ DataSource       ╭ ID  : govulndb 
                               │                  ├ Name: The Go Vulnerability Database 
                               │                  ╰ URL : https://pkg.go.dev/vuln/ 
                               ├ Fingerprint     : sha256:6903b586f054ff99c7a52ccd1aa0bf3f2da92ef8f20a51b5030e8
                               │                   a34989ddda9 
                               ├ Title           : net/http: golang: net/http: Denial of Service via race
                               │                   condition when handling oversized HTTP/1 requests 
                               ├ Description     : For HTTP/1 servers, when MaxBytesReader's limit is exceeded,
                               │                    "Connection: close" header is automatically set without
                               │                   synchronization, which might race with another header being
                               │                   set explicitly in the server handler. As a result, an HTTP/1
                               │                    server that utilizes MaxBytesReader or MaxBytesHandler can
                               │                   crash due to runtime panic if its handler reads the request
                               │                   body concurrently with writing the response header. 
                               ├ Severity        : MEDIUM 
                               ├ CweIDs                  
                               │                  ───────
                               │                  CWE-362
                               │                  CWE-820
                               │                  
                               ├ VendorSeverity   ╭ alma       : 2 
                               │                  ├ amazon     : 3 
                               │                  ├ bitnami    : 2 
                               │                  ├ oracle-oval: 2 
                               │                  ├ photon     : 2 
                               │                  ├ redhat     : 2 
                               │                  ╰ rocky      : 2 
                               ├ CVSS             ╭ bitnami ╭ V3Vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:
                               │                  │         │           N/A:H 
                               │                  │         ╰ V3Score : 5.9 
                               │                  ╰ redhat  ╭ V3Vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:
                               │                            │           N/A:H 
                               │                            ╰ V3Score : 5.9 
                               ├ References                                                                    
                               │                  ─────────────────────────────────────────────────────────────
                               │                  https://access.redhat.com/errata/RHSA-2026:102586            
                               │                  https://access.redhat.com/errata/RHSA-2026:102587            
                               │                  https://access.redhat.com/security/cve/CVE-2026-97054        
                               │                  https://bugzilla.redhat.com/2571442                          
                               │                  https://bugzilla.redhat.com/2571443                          
                               │                  https://bugzilla.redhat.com/2571444                          
                               │                  https://bugzilla.redhat.com/2571445                          
                               │                  https://bugzilla.redhat.com/2571446                          
                               │                  https://bugzilla.redhat.com/2571447                          
                               │                  https://bugzilla.redhat.com/2571448                          
                               │                  https://bugzilla.redhat.com/2571449                          
                               │                  https://bugzilla.redhat.com/2571450                          
                               │                  https://bugzilla.redhat.com/2571451                          
                               │                  https://bugzilla.redhat.com/2571452                          
                               │                  https://bugzilla.redhat.com/2571453                          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571442          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571443          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571444          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571445          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571446          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571447          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571448          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571449          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571450          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571451          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571452          
                               │                  https://bugzilla.redhat.com/show_bug.cgi?id=2571453          
                               │                  https://creativecommons.org/licenses/by/4.0/                 
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97033
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97034
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97035
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97036
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97037
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97038
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97039
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97040
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97041
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97042
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97043
                               │                  https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-97054
                               │                  https://errata.almalinux.org/10/ALSA-2026-102587.html        
                               │                  https://errata.rockylinux.org/RLSA-2026:102586               
                               │                  https://go.dev/cl/862185                                     
                               │                  https://go.dev/issue/82563                                   
                               │                  https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM    
                               │                  https://linux.oracle.com/cve/CVE-2026-97054.html             
                               │                  https://linux.oracle.com/errata/ELSA-2026-102592.html        
                               │                  https://nvd.nist.gov/vuln/detail/CVE-2026-97054              
                               │                  https://pkg.go.dev/vuln/GO-2026-6859                         
                               │                  https://www.cve.org/CVERecord?id=CVE-2026-97054              
                               │                  
                               ├ PublishedDate   : 2026-11-11T05:19:58.943Z 
                               ╰ LastModifiedDate: 2026-11-16T16:17:56.29Z 
```
