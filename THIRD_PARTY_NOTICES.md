# Third-Party Notices

This project uses third-party open-source software. This document lists the principal
bundled dependencies, their versions, copyright holders, and applicable license
references, as reported by Python packaging metadata and project homepages.

## Primary Dependency

| Name | Version | License | Copyright | Homepage |
|------|---------|---------|-----------|----------|
| DeepEval | 4.3.6 | Apache-2.0 | Copyright (c) 2023-2024 Confident AI | https://github.com/confident-ai/deepeval |

The `LICENSE` file included in this repository is the DeepEval Apache-2.0 license text,
provided for attribution purposes only. This project does not claim ownership of DeepEval.

## Direct Runtime Dependencies

| Name | Version | License | Copyright | Notes |
|------|---------|---------|-----------|-------|
| openai | >=1.40.0 | MIT | Copyright (c) OpenAI | DeepEval judge model integration |
| pydantic | >=2.11.7 | MIT | Copyright (c) Pydantic Services Inc. | Configuration and validation |
| python-dotenv | ^1.1.1 | BSD-3-Clause | Copyright (c) Saurabh Kumar | `.env` loading |
| tqdm | ^4.66.1 | MIT | Copyright (c) tqdm developers | Progress bars |

## Indirect / Test Dependencies

| Name | Version | License | Copyright |
|------|---------|---------|-----------|
| pytest | >=8.0.0 | MIT | Copyright (c) Holger Krekel et al. |
| pytest-asyncio | >=0.23.0 | Apache-2.0 | Copyright (c) pytest-asyncio contributors |
| pytest-json-report | >=1.0.0 | MIT | Copyright (c) pico-zyq |
| requests | ^2.31.0 | Apache-2.0 | Copyright (c) Kenneth Reitz |
| rich | >=13.6.0, <15.0.0 | MIT | Copyright (c) Will McGugan |
| typer | >=0.9,<1.0.0 | MIT | Copyright (c) Sebastián Ramírez |
| click | >=8.0.0,<8.4.0 | BSD-3-Clause | Copyright (c) Pallets Projects |
| tabulate | ^0.9.0 | MIT | Copyright (c) Sergey Astanin |
| portalocker | * | BSD-3-Clause | Copyright (c) Window |
| opentelemetry-api | ^1.24.0 | Apache-2.0 | Copyright (c) The OpenTelemetry Authors |
| opentelemetry-sdk | ^1.24.0 | Apache-2.0 | Copyright (c) The OpenTelemetry Authors |
| confident-trace | >=0.1.14,<0.2.0 | Apache-2.0 | Copyright (c) Confident AI |
| posthog | * | MIT | Copyright (c) PostHog |
| tenacity | >=8.0.0,<=10.0.0 | Apache-2.0 | Copyright (c) Julien Danjou |
| jiter | * | MIT | Copyright (c) Jiter authors |
| httpx2 | * | BSD-3-Clause | Copyright (c) HTTPX contributors |
| httpcore2 | * | BSD-3-Clause | Copyright (c) Tom Christie |
| sniffio | * | MIT/Apache-2.0 dual | Copyright (c) Seth Michael Larson |
| truststore | * | MPL-2.0 | Copyright (c) Sergey Tikhonov |
| wrapt | * | BSD-3-Clause | Copyright (c) Graham Dumpleton |
| annotated-doc | * | MIT | Copyright (c) |
| asgiref | * | BSD-3-Clause | Copyright (c) Django Software Foundation |
| backoff | * | MIT | Copyright (c) Cory Benfield |
| distro | * | MIT | Copyright (c) Igor Liksakov |
| grpcio | * | Apache-2.0 | Copyright (c) The gRPC Authors |
| googleapis-common-protos | * | Apache-2.0 | Copyright (c) Google LLC |
| httpx2 | * | BSD-3-Clause | Copyright (c) HTTPX contributors |
| jiter | * | MIT | Copyright (c) Jiter authors |
| markdown-it-py | * | MIT | Copyright (c) Artem Mityaev |
| mdurl | * | MIT | Copyright (c) Peter Williamson |
| nest_asyncio | * | Apache-2.0 | Copyright (c) A. Jesse Jiryu Davis |
| opentelemetry-util-http | * | Apache-2.0 | Copyright (c) The OpenTelemetry Authors |
| pyfiglet | * | Python Artistic License | Copyright (c) Peter Waller |
| pyperclip | * | BSD-3-Clause | Copyright (c) Al Sweigart |
| questionary | * | MIT | Copyright (c) ask |
| shellingham | * | MIT | Copyright (c) David Ford |
| wheel | * | MIT | Copyright (c) Ian Bicking |
| opentelemetry-instrumentation | * | Apache-2.0 | Copyright (c) The OpenTelemetry Authors |
| opentelemetry-semantic-conventions | * | Apache-2.0 | Copyright (c) The OpenTelemetry Authors |

> Versions shown are resolved minimums or installs at the time of this commit. Refer to
> `pip freeze` in the project environment for exact resolved versions.

## No Other Copied Code

No source files from DeepEval or any other repository were copied into this project.
Only DeepEval's installed Python package is used as a third-party dependency.
