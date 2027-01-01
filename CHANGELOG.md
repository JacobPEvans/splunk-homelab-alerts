# Changelog

## [0.62.2](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.62.1...v0.62.2) (2027-01-01)


### Bug Fixes

* **alerts:** name the silent indexes and systems in the weekly message ([#185](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/185)) ([e1ab2d8](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/e1ab2d898826e99a5e4686450094ffd8bee8d451))

## [0.62.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.62.0...v0.62.1) (2027-01-01)


### Bug Fixes

* **app:** show the released version in app.conf ([#183](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/183)) ([c5d8c7d](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/c5d8c7d0ecfedc368391c48c64296ca92801f5af))

## [0.62.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.61.0...v0.62.0) (2026-12-31)


### Features

* **alerts:** report how many tokens a new Claude session starts with ([#181](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/181)) ([724cb67](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/724cb671a08a6f87d622b45f0f54ba1621d18c31))

## [0.61.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.60.0...v0.61.0) (2026-12-30)


### Features

* **alerts:** alert on changed Splunk rights and on searches for audit records ([#178](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/178)) ([abab27c](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/abab27cbb499fc9d9ed4386dd2440bb1c43a90c1))
* **alerts:** alert when a service restarts in a loop ([#179](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/179)) ([22a6c8f](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/22a6c8f9b8661468ffda9de3b4ff04917ea1b4d0))

## [0.60.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.59.1...v0.60.0) (2026-12-30)


### Features

* **alerts:** alert when the router is reached from outside ([#176](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/176)) ([f91195c](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/f91195c998f7c879908e1c6a4a92afd40afb6e6a))

## [0.59.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.59.0...v0.59.1) (2026-12-30)


### Bug Fixes

* **alerts:** give each slow job a ticket of its own ([#173](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/173)) ([c1aef87](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/c1aef87a44057824de3a57e752c1797f70a12c18))

## [0.59.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.58.0...v0.59.0) (2026-12-30)


### Features

* **alerts:** alert on every single job run over 10 minutes ([#171](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/171)) ([98d3882](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/98d3882a3a294096cc6b2af8de49265b8583f95a))

## [0.58.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.57.0...v0.58.0) (2026-12-30)


### Features

* alert when a node sends no firewall log ([#169](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/169)) ([2c2a185](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/2c2a1855b421ead2fbe1bb70448f3ed35e4e4455))

## [0.57.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.56.0...v0.57.0) (2026-12-29)


### Features

* **alerts:** send fewer messages that need no action ([#167](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/167)) ([ebf3489](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/ebf34897f8e3c934ee1fc52d34daedb65240c700))

## [0.56.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.55.1...v0.56.0) (2026-12-28)


### Features

* alert when a steady log feed falls silent ([#165](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/165)) ([fe902a9](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/fe902a94a320fbe300a8d3ace2db5dedb2463cbf))

## [0.55.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.55.0...v0.55.1) (2026-12-28)


### Bug Fixes

* sort all rows before a search cuts its list ([#163](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/163)) ([19ee6e8](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/19ee6e839bc3b50e363355a864ff716074e72877))

## [0.55.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.54.0...v0.55.0) (2026-12-28)


### Features

* report a container that Docker could not start ([#161](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/161)) ([8833d90](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/8833d90e382de49ae29d9c518e35fbc7c140d100))

## [0.54.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.53.0...v0.54.0) (2026-12-28)


### Features

* **alerts:** report declared copy jobs that send no report ([#159](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/159)) ([dd3176a](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/dd3176aaa449355b2d444e9baa7c3585399a86f0))

## [0.53.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.52.0...v0.53.0) (2026-12-28)


### Features

* **alerts:** name the subject and its number in every summary ([#157](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/157)) ([266e16e](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/266e16e1410f894d727307dba6b26863cdfadd59))

## [0.52.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.51.0...v0.52.0) (2026-12-28)


### Features

* **alerts:** report each silent index and system once, and list the rest weekly ([#154](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/154)) ([b725ec8](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/b725ec86025faeb548b95ddbca09d8acdc586b1c))

## [0.51.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.50.0...v0.51.0) (2026-12-27)


### Features

* **alerts:** take in the secret store, router and Proxmox rules ([#152](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/152)) ([5eb5429](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/5eb54295bee0ffcb7ed1914829dee0eac2a07c5d))

## [0.50.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.49.0...v0.50.0) (2026-12-27)


### Features

* **alerts:** take in the setup, backup, agent and Mac health rules ([#150](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/150)) ([97d09e5](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/97d09e5bee83c6df863df803d85386bd12bd8cb1))

## [0.49.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.48.0...v0.49.0) (2026-12-27)


### Features

* **alerts:** take in the hardware, network, model and workstation rules ([#148](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/148)) ([4e0e0e5](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/4e0e0e5d24262b6a66f19738685dc40f8df3a998))

## [0.48.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.47.2...v0.48.0) (2026-12-27)


### Features

* **alerts:** let the app deliver its own alerts through one address ([#146](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/146)) ([bb81527](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/bb8152717917a346e85ef03fbab301e4e783ec1a))

## [0.47.2](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.47.1...v0.47.2) (2026-12-27)


### Bug Fixes

* **alerts:** return the area of a recovered alert and repeat a finding once a day ([#144](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/144)) ([cc7da8f](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/cc7da8fd97f834f4d44733d81c73964538db71df))

## [0.47.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.47.0...v0.47.1) (2026-12-27)


### Bug Fixes

* **alerts:** keep smart home jobs out of the protected names ([#142](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/142)) ([96f5bcd](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/96f5bcdc0867813a6d4fc62bc99b713c9c966423))

## [0.47.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.46.1...v0.47.0) (2026-12-27)


### Features

* **alerts:** give every alert one of three levels ([#140](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/140)) ([3b0e0df](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/3b0e0df9b1284313646819db4f537d78408ce55c))

## [0.46.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.46.0...v0.46.1) (2026-12-27)


### Bug Fixes

* **alerts:** watch the pgBackRest clean-up units ([#138](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/138)) ([5369b71](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/5369b719e2a8ee3486e2907b7894a901bf62ce99))

## [0.46.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.45.0...v0.46.0) (2026-12-25)


### Features

* **alerts:** report an agent whose checks fail or stay silent ([#136](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/136)) ([fdd5cd6](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/fdd5cd68bf04f5e51dcee5f78692c79d50b0b6af))

## [0.45.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.44.0...v0.45.0) (2026-12-25)


### Features

* **alerts:** report addresses that the web proxy refused ([#132](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/132)) ([a73c9b6](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/a73c9b647da33a2d9440426612e606712021b30c))

## [0.44.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.43.0...v0.44.0) (2026-12-25)


### Features

* **alerts:** open one ticket per Semaphore job that keeps failing ([#133](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/133)) ([34ffad8](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/34ffad808194713daa044bc189db1f301e75ad35))

## [0.43.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.42.0...v0.43.0) (2026-12-25)


### Features

* **alerts:** report the same finding at most once a day ([#130](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/130)) ([385fd6b](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/385fd6b1a62d4c2607551b2a49ed80c18d42b40a))

## [0.42.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.41.0...v0.42.0) (2026-12-24)


### Features

* **alerts:** report a lost link between the Macs of the model cluster ([#128](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/128)) ([af7d7a5](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/af7d7a5036d90325546c8288934d67f389f391e6))

## [0.41.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.40.2...v0.41.0) (2026-12-24)


### Features

* add four review searches that an agent runs by name ([41eb0f4](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/41eb0f449211171abd875eee81f8359dcb631667))
* add named searches for the daily reviews ([#126](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/126)) ([41eb0f4](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/41eb0f449211171abd875eee81f8359dcb631667))
* name each guest without a backup and each backup job that stays away ([#125](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/125)) ([e4cff01](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/e4cff014f028df4e26a21ff20e83b4a300f09aa4))

## [0.40.2](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.40.1...v0.40.2) (2026-12-24)


### Bug Fixes

* **alerts:** count Semaphore runs stopped by the job wrapper as cut by their limit ([#123](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/123)) ([ad0d55d](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/ad0d55df15f3fd9283cadbce279533cf4f8859c9))

## [0.40.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.40.0...v0.40.1) (2026-12-24)


### Bug Fixes

* **alerts:** report an alert as over after 24 hours without a hit ([#121](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/121)) ([97b1388](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/97b1388ffa6bb37ba8c5adc2f906a205fd6890c9))

## [0.40.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.39.1...v0.40.0) (2026-12-24)


### Features

* **alerts:** name the jobs that come close to their time limit ([#119](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/119)) ([3ba62ea](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/3ba62ea0b835d8fd65e22fa21ed1b93cccc04534))
* **alerts:** report a job that its time limit ended ([#118](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/118)) ([9e23d30](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/9e23d307dd7acedd6fc58901815d96f250d35641))

## [0.39.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.39.0...v0.39.1) (2026-12-24)


### Bug Fixes

* **alerts:** name one owner in the silence detectors ([#116](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/116)) ([9aed4b4](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/9aed4b4a586fe694fd504da5488abdef2204b730))

## [0.39.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.38.0...v0.39.0) (2026-12-23)


### Features

* **alerts:** report alerts that have recovered ([#114](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/114)) ([f91417b](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/f91417b8548552835fcdd4191485cf96dc2aedbe))

## [0.38.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.37.0...v0.38.0) (2026-12-23)


### Features

* **alerts:** report launchd jobs that keep failing ([#112](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/112)) ([3366a61](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/3366a6128226e409d5ed99f14c6bdfd97b77375d))

## [0.37.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.36.0...v0.37.0) (2026-12-23)


### Features

* **hermes:** alert when a tracker tool server stays parked ([#110](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/110)) ([c1e165a](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/c1e165ac5b4cb377b51f399a6409215c33781b27))

## [0.36.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.35.2...v0.36.0) (2026-12-23)


### Features

* **alerts:** report Semaphore jobs that never succeed ([#108](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/108)) ([03ea203](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/03ea20345aa68874099cdebf291402c9319c7d77))

## [0.35.2](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.35.1...v0.35.2) (2026-12-22)


### Bug Fixes

* leave unreadable sizes out of the object store alert ([#105](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/105)) ([4483169](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/4483169413d90569117c6c6248c2df6db78c9bd6))
* let the router database alert need a lasting or shared fault ([#106](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/106)) ([cad0aad](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/cad0aadf373af700e73f2800d1e9e37962ba8e74))

## [0.35.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.35.0...v0.35.1) (2026-12-22)


### Bug Fixes

* quote the alert hub fields inside the shared macro ([#103](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/103)) ([71feb2f](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/71feb2f401fea552e9fd3b7c9910420f856b77f3))

## [0.35.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.34.0...v0.35.0) (2026-12-22)


### Features

* alert once a day per job that runs far too long ([#101](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/101)) ([4e93b16](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/4e93b16824934461060ea46d5761bd534b719c78))

## [0.34.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.33.0...v0.34.0) (2026-12-22)


### Features

* alert when a Hermes host reports its model route down ([#99](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/99)) ([6d34912](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/6d34912029ebcc7c9bd65dba4e7353119ea4f8f0))

## [0.33.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.32.1...v0.33.0) (2026-12-22)


### Features

* alert when a host's OpenBao logins are refused ([#97](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/97)) ([0510cfa](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/0510cfa0640b9715ab515946bf2c3649c8b437aa))

## [0.32.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.32.0...v0.32.1) (2026-12-21)


### Bug Fixes

* declare the zammad alert action parameters ([#95](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/95)) ([3a9dd1d](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/3a9dd1deefbea8a3de8759ba7f7c57f578dee833))

## [0.32.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.31.1...v0.32.0) (2026-12-20)


### Features

* **reports:** add the daily agent-eval Slack report ([#93](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/93)) ([757c787](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/757c787f1d2cd2d2160e4a3d4df7ea835adfc0d3))

## [0.31.1](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.31.0...v0.31.1) (2026-12-19)


### Bug Fixes

* keep alert result fields when adding hub fields ([#91](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/91)) ([0ba6e7d](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/0ba6e7d4c379aadaa0189cf2d9d8d270f26ec3d8))

## [0.31.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.30.0...v0.31.0) (2026-12-19)


### Features

* emit alert hub fields from every search and page only for actionable alerts ([#89](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/89)) ([b291f19](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/b291f19f07fb13de05114dcb51b7bfddc9ca9edd))

## [0.30.0](https://github.com/JacobPEvans/splunk-homelab-alerts/compare/v0.29.0...v0.30.0) (2026-12-19)


### Features

* **alerts:** add container and IaC failure searches ([#86](https://github.com/JacobPEvans/splunk-homelab-alerts/issues/86)) ([951b28c](https://github.com/JacobPEvans/splunk-homelab-alerts/commit/951b28c85f3786d07f60eeb63a42bc973655b85f))

## [0.29.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.28.0...v0.29.0) (2026-11-22)


### Features

* **alerts:** alert when Mac memory use stays above threshold ([#83](https://github.com/dryvist/splunk-homelab-alerts/issues/83)) ([3333138](https://github.com/dryvist/splunk-homelab-alerts/commit/3333138792e9787b5e8f9cb6f4d0e36773937f60))

## [0.28.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.27.0...v0.28.0) (2026-11-22)


### Features

* **alerts:** alert when agent delegation routing fails ([#81](https://github.com/dryvist/splunk-homelab-alerts/issues/81)) ([76f36bb](https://github.com/dryvist/splunk-homelab-alerts/commit/76f36bbc41864a22b38155e76f1d8e275e856c4a))

## [0.27.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.26.0...v0.27.0) (2026-11-21)


### Features

* **alerts:** alert when a GitHub runner's OpenBao login fails ([#79](https://github.com/dryvist/splunk-homelab-alerts/issues/79)) ([db348c4](https://github.com/dryvist/splunk-homelab-alerts/commit/db348c4b24874588f9e0812daf5e407f1b0664c2))

## [0.26.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.25.0...v0.26.0) (2026-11-09)


### Features

* **agent:** opencode-local run j-474823be64861dda ([b5a2f36](https://github.com/dryvist/splunk-homelab-alerts/commit/b5a2f36a88f1b671daff968c9024f7ab75d77a62))
* **hermes:** add the cron delivered-run rate search ([#73](https://github.com/dryvist/splunk-homelab-alerts/issues/73)) ([b5a2f36](https://github.com/dryvist/splunk-homelab-alerts/commit/b5a2f36a88f1b671daff968c9024f7ab75d77a62))

## [0.25.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.24.0...v0.25.0) (2026-11-07)


### Features

* **alerts:** add disabled local agent detectors ([#70](https://github.com/dryvist/splunk-homelab-alerts/issues/70)) ([fb3c2b3](https://github.com/dryvist/splunk-homelab-alerts/commit/fb3c2b321c06a95c097fef0ac4dfc9f025040e48))

## [0.24.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.23.1...v0.24.0) (2026-10-30)


### Features

* **alerts:** detect a vzdump guest backup that starts and never ends ([#68](https://github.com/dryvist/splunk-homelab-alerts/issues/68)) ([4a6af33](https://github.com/dryvist/splunk-homelab-alerts/commit/4a6af334f49709e34a4baa97cd3d73a18ed69c68))

## [0.23.1](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.23.0...v0.23.1) (2026-10-28)


### Bug Fixes

* **alerts:** remove ZFS pool, drive SMART and macOS freeze detectors ([#66](https://github.com/dryvist/splunk-homelab-alerts/issues/66)) ([fbeacff](https://github.com/dryvist/splunk-homelab-alerts/commit/fbeacff322bd36e379bf2bf0a8ae1fa3db17e204))

## [0.23.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.22.0...v0.23.0) (2026-10-27)


### Features

* **alerts:** add macOS freeze and WindowServer watchdog alert ([#64](https://github.com/dryvist/splunk-homelab-alerts/issues/64)) ([a67c728](https://github.com/dryvist/splunk-homelab-alerts/commit/a67c72875dd1bd7b5819e225d6148297a6b18a90))

## [0.22.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.21.0...v0.22.0) (2026-10-27)


### Features

* **alerts:** add ZFS pool and drive SMART detectors ([#62](https://github.com/dryvist/splunk-homelab-alerts/issues/62)) ([6129668](https://github.com/dryvist/splunk-homelab-alerts/commit/6129668b36a59c55974c726d3545767f44754d4f))

## [0.21.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.20.1...v0.21.0) (2026-10-27)


### Features

* **alerts:** cover every scheduled backup job and PVE/PBS outcomes ([#60](https://github.com/dryvist/splunk-homelab-alerts/issues/60)) ([05a686d](https://github.com/dryvist/splunk-homelab-alerts/commit/05a686d67e286bc65b2d5bfc0d104ec788d0a39b))

## [0.20.1](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.20.0...v0.20.1) (2026-10-26)


### Bug Fixes

* **alerts:** enable the Homebox backup silence alert ([2347c1e](https://github.com/dryvist/splunk-homelab-alerts/commit/2347c1e34d686f3bce15f3a11537671957744267))
* **alerts:** enable the Homebox backup silence alert ([#58](https://github.com/dryvist/splunk-homelab-alerts/issues/58)) ([5e8a451](https://github.com/dryvist/splunk-homelab-alerts/commit/5e8a451a56076392752c8d823f3002c334dcf8e1))

## [0.20.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.19.0...v0.20.0) (2026-10-25)


### Features

* cover the Nautobot backup units in the backup alerts ([#56](https://github.com/dryvist/splunk-homelab-alerts/issues/56)) ([b41e67b](https://github.com/dryvist/splunk-homelab-alerts/commit/b41e67b61194a8a04bed3ad2d9f8229a1e16d1be))

## [0.19.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.18.0...v0.19.0) (2026-10-25)


### Features

* alert on failed and silent backup units ([#54](https://github.com/dryvist/splunk-homelab-alerts/issues/54)) ([b7b5053](https://github.com/dryvist/splunk-homelab-alerts/commit/b7b50537e65977f497998b4f35645bfbac6e794f))

## [0.18.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.17.0...v0.18.0) (2026-10-24)


### Features

* **alerts:** enable storage capacity and database alerts ([#52](https://github.com/dryvist/splunk-homelab-alerts/issues/52)) ([8bcfa36](https://github.com/dryvist/splunk-homelab-alerts/commit/8bcfa361c832cb0dd06a2b645cffd4b30b84649f))

## [0.17.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.16.0...v0.17.0) (2026-10-23)


### Features

* add capacity and router database alerts ([#49](https://github.com/dryvist/splunk-homelab-alerts/issues/49)) ([86b26e8](https://github.com/dryvist/splunk-homelab-alerts/commit/86b26e8fd4d9b2fd5584c4ddef390b68b04ad71c))

## [0.16.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.15.0...v0.16.0) (2026-10-23)


### Features

* **alerts:** add and enable UniFi Network CEF silence detector ([#47](https://github.com/dryvist/splunk-homelab-alerts/issues/47)) ([9835e09](https://github.com/dryvist/splunk-homelab-alerts/commit/9835e09d6efdf2d57816852764dc0bf1a24509d9))

## [0.15.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.14.0...v0.15.0) (2026-10-22)


### Features

* **alerts:** alert on homebox-backup unit failures and silence ([#45](https://github.com/dryvist/splunk-homelab-alerts/issues/45)) ([0ea5454](https://github.com/dryvist/splunk-homelab-alerts/commit/0ea54541e8ec7d7f3473353b6dafeefe5f9640eb))

## [0.14.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.13.0...v0.14.0) (2026-10-20)


### Features

* add shared OS log index macro ([#43](https://github.com/dryvist/splunk-homelab-alerts/issues/43)) ([f342cce](https://github.com/dryvist/splunk-homelab-alerts/commit/f342ccec8caa1812d30b423983be371f92c963ea))

## [0.13.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.12.0...v0.13.0) (2026-10-17)


### Features

* **alerts:** page when all CI runners are offline ([#38](https://github.com/dryvist/splunk-homelab-alerts/issues/38)) ([a7fde13](https://github.com/dryvist/splunk-homelab-alerts/commit/a7fde13bf9061f84d00c4cf8b16ed40bb224bc86))

## [0.12.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.11.0...v0.12.0) (2026-10-14)


### Features

* **splunk:** alert on LiteLLM classifier failures ([#36](https://github.com/dryvist/splunk-homelab-alerts/issues/36)) ([936c81b](https://github.com/dryvist/splunk-homelab-alerts/commit/936c81bd37c12642b524879e0badeb4d2e1c59c4))

## [0.11.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.10.0...v0.11.0) (2026-10-14)


### Features

* **alerts:** add the Cribl output failure detector ([#34](https://github.com/dryvist/splunk-homelab-alerts/issues/34)) ([996430b](https://github.com/dryvist/splunk-homelab-alerts/commit/996430bce14d2615e24bf4a7fe42b0137ccb3009))

## [0.10.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.9.0...v0.10.0) (2026-10-13)


### Features

* **alerts:** enable the hermes errors detector ([#31](https://github.com/dryvist/splunk-homelab-alerts/issues/31)) ([3dacbc1](https://github.com/dryvist/splunk-homelab-alerts/commit/3dacbc1bedc072bb5f89f42e353fd8954c10e95e))

## [0.9.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.8.0...v0.9.0) (2026-10-12)


### Features

* **alerts:** add shared error-terms macro and a Hermes errors detector ([008e341](https://github.com/dryvist/splunk-homelab-alerts/commit/008e341188b238717fe0fe143f59298bf5542ad3))
* **alerts:** add shared error-terms macro and a Hermes errors detector ([#29](https://github.com/dryvist/splunk-homelab-alerts/issues/29)) ([a9b1d4b](https://github.com/dryvist/splunk-homelab-alerts/commit/a9b1d4bf1309334434dc6c1bf1251c93c66fc0ed))

## [0.8.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.7.2...v0.8.0) (2026-10-11)


### Features

* add disabled Nautobot drift alert ([#27](https://github.com/dryvist/splunk-homelab-alerts/issues/27)) ([3c66221](https://github.com/dryvist/splunk-homelab-alerts/commit/3c662214081de774edefa2021bc149d87cf3185d))

## [0.7.2](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.7.1...v0.7.2) (2026-10-08)


### Bug Fixes

* **ci:** set the repository for the draft publish step ([#16](https://github.com/dryvist/splunk-homelab-alerts/issues/16)) ([f345900](https://github.com/dryvist/splunk-homelab-alerts/commit/f345900c474d699f98389a182349dbc6482a8cf8))

## [0.7.1](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.7.0...v0.7.1) (2026-10-08)


### Bug Fixes

* **ci:** grant the package job the permission its reusable call needs ([#14](https://github.com/dryvist/splunk-homelab-alerts/issues/14)) ([ffc3c22](https://github.com/dryvist/splunk-homelab-alerts/commit/ffc3c22014311fd6d14a6571795b311ccd210099))
* **release:** attach the tarball to a draft before publishing ([#13](https://github.com/dryvist/splunk-homelab-alerts/issues/13)) ([33a51d2](https://github.com/dryvist/splunk-homelab-alerts/commit/33a51d2a4684e91b3c44918aab5960f510e4f3e4))

## [0.7.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.6.0...v0.7.0) (2026-10-08)


### Features

* **splunk:** add tiered token usage report ([ecc4759](https://github.com/dryvist/splunk-homelab-alerts/commit/ecc4759f8d93f3a186ed74a2c6d887b33bdad130))
* **splunk:** add tiered token usage report ([c446abf](https://github.com/dryvist/splunk-homelab-alerts/commit/c446abf4ae7ee1c8c960a51d8d79312e055e8884))

## [0.6.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.5.0...v0.6.0) (2026-10-05)


### Features

* package the silence detectors and two burst/by-host detectors, disabled ([00186a8](https://github.com/dryvist/splunk-homelab-alerts/commit/00186a8d7beb895bf71d9257a90ddae33d7a48b1))

## [0.5.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.4.0...v0.5.0) (2026-10-03)


### Features

* add four disabled audit and dead-man detectors ([c632a07](https://github.com/dryvist/splunk-homelab-alerts/commit/c632a0786f7c148e6d18b854f23d93393db6f570))

## [0.4.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.3.0...v0.4.0) (2026-10-03)


### Features

* **alerts:** count redaction-pattern matches in agent transcript indexes ([08a9068](https://github.com/dryvist/splunk-homelab-alerts/commit/08a9068a30016c007392f1b209220f73983c8053))

## [0.3.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.2.0...v0.3.0) (2026-10-03)


### Features

* add a node disk I/O pressure detector, disabled ([df76787](https://github.com/dryvist/splunk-homelab-alerts/commit/df76787fb7a9ec9955b917ab354d08a34357924c))

## [0.2.0](https://github.com/dryvist/splunk-homelab-alerts/compare/v0.1.0...v0.2.0) (2026-10-02)


### Features

* Splunk app providing the zammad alert action ([2fe5fe1](https://github.com/dryvist/splunk-homelab-alerts/commit/2fe5fe1da9735ee07c4a742fa121f7ce23d3f745))
