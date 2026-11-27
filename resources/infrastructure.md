# Domain, IP & Website Intelligence

[Back to the index](../README.md)

Use passive public records to research your own or explicitly authorized infrastructure, and publicly documented indicators of compromise. Do not actively probe third-party systems without permission.

**Effectiveness guide:** High = particularly useful for the stated task when adequate data exists; Medium = useful for leads or corroboration. These are qualitative editorial assessments, not measured accuracy, test results or guarantees. Service availability, access and features may change.

## Tools (12)

### [Shodan](https://www.shodan.io/)

Indexed observations of internet-facing services.

(*How to use:* Search an authorized IP or hostname and review existing observations and timestamps. *Effectiveness:* High for indexed exposure; observations can be stale or incomplete.)

### [Censys](https://search.censys.io/)

Public internet host and certificate observations.

(*How to use:* Look up authorized assets or public indicators and compare host and certificate records. *Effectiveness:* High for indexed assets; shared infrastructure complicates attribution.)

### [GreyNoise](https://viz.greynoise.io/)

Context on internet-scanning IP addresses.

(*How to use:* Look up an IP from an authorized incident log and review the available classification. *Effectiveness:* High for known scanner context; absence of data is not proof of safety.)

### [DNSDumpster](https://dnsdumpster.com/)

Domain and DNS mapping.

(*How to use:* Review public DNS data for an authorized domain; cross-check important records. *Effectiveness:* Medium to high for reconnaissance context; coverage is incomplete.)

### [ViewDNS.info](https://viewdns.info/)

DNS and public network lookup tools.

(*How to use:* Select a DNS lookup and compare records for an authorized asset. *Effectiveness:* Medium to high for DNS context; shared IPs are weak ownership evidence.)

### [BuiltWith](https://builtwith.com/)

Website technology profiling.

(*How to use:* Enter a public website or authorized domain and inspect detected technology categories. *Effectiveness:* Medium to high for visible technologies; detections can be outdated or incorrect.)

### [Netcraft Site Report](https://sitereport.netcraft.com/)

Public website hosting and technology context.

(*How to use:* Look up a public site and compare reported infrastructure with independent DNS records. *Effectiveness:* Medium to high for context; observations can be incomplete.)

### [urlscan.io](https://urlscan.io/)

Search existing public website scan reports.

(*How to use:* Search for existing public reports of a known public indicator; review screenshots and requests. *Effectiveness:* High when scans exist; avoid submitting private URLs, tokens or internal links.)

### [Whoxy](https://www.whoxy.com/archive.php)

Historical public domain-registration data.

(*How to use:* Look up an authorized domain and compare historical registration records where available. *Effectiveness:* Medium for historical context; privacy redaction and paid access limit coverage.)

### [DomainTools WHOIS](https://whois.domaintools.com/)

Domain registration research.

(*How to use:* Inspect public registration records for authorized domains or public indicators. *Effectiveness:* Medium to high for available records; privacy redaction and shared registrations limit attribution.)

### [Netlas](https://netlas.io/)

Search indexed internet asset data.

(*How to use:* Review existing observations for an authorized host or domain. *Effectiveness:* Medium to high for indexed infrastructure; timestamps and coverage matter.)

### [FOFA](https://en.fofa.info/)

Internet asset search index.

(*How to use:* Query an authorized asset identifier and compare existing records with another index. *Effectiveness:* Medium to high for complementary coverage; not proof of current exposure.)

## Suggested workflow

Begin with an authorized asset or public indicator, compare passive records and observation dates, record the source of each claim, and avoid inferring common ownership from shared hosting alone.

[Back to the index](../README.md)
