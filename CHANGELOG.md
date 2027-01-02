# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.164.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.164.2...v0.164.3) (2027-01-02)


### Bug Fixes

* **indexes:** keep Semaphore run records for 36500 days ([#1237](https://github.com/jpe-ansible/ansible-splunk/issues/1237)) ([1960606](https://github.com/jpe-ansible/ansible-splunk/commit/1960606aaced397c2144c5c70ad2847f31ba423e))

## [0.164.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.164.1...v0.164.2) (2027-01-02)


### Bug Fixes

* **site:** take the restart policy role from the platform collection ([#1235](https://github.com/jpe-ansible/ansible-splunk/issues/1235)) ([90abf46](https://github.com/jpe-ansible/ansible-splunk/commit/90abf4636771216d7968fe5b7b473d7e68c54223))

## [0.164.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.164.0...v0.164.1) (2027-01-02)


### Bug Fixes

* **splunk_docker:** pin the hashes of the pinned driver and rclone versions ([#1233](https://github.com/jpe-ansible/ansible-splunk/issues/1233)) ([c24cbcc](https://github.com/jpe-ansible/ansible-splunk/commit/c24cbcc999cd9324abf995068b6daf7032545eb5))

## [0.164.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.163.0...v0.164.0) (2027-01-02)


### Features

* **splunk:** declare a search identity for the release tests ([#1184](https://github.com/jpe-ansible/ansible-splunk/issues/1184)) ([f2be525](https://github.com/jpe-ansible/ansible-splunk/commit/f2be52526e385284e229e33304005e1912e8328f))

## [0.163.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.162.1...v0.163.0) (2027-01-02)


### Features

* **search:** filter the homelab check like the shared search role ([#1229](https://github.com/jpe-ansible/ansible-splunk/issues/1229)) ([d342185](https://github.com/jpe-ansible/ansible-splunk/commit/d34218568dccfae6cec3c4eed24b08f064b75e8d))

## [0.162.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.162.0...v0.162.1) (2027-01-02)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.62.2 ([#1228](https://github.com/jpe-ansible/ansible-splunk/issues/1228)) ([8ffe647](https://github.com/jpe-ansible/ansible-splunk/commit/8ffe647fcd87a1cf83b283192a93046c939ddc5f))

## [0.162.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.161.0...v0.162.0) (2027-01-01)


### Features

* **search:** give each login one role built from index classes ([#1211](https://github.com/jpe-ansible/ansible-splunk/issues/1211)) ([cba115e](https://github.com/jpe-ansible/ansible-splunk/commit/cba115e3d776f0892ccaaa54bae4ad3cefde14f8))

## [0.161.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.160.1...v0.161.0) (2027-01-01)


### Features

* **splunk:** give the homelab check its own search-only login ([#1194](https://github.com/jpe-ansible/ansible-splunk/issues/1194)) ([02fbef7](https://github.com/jpe-ansible/ansible-splunk/commit/02fbef7ad1396fd718697505b9d587b1eaadfcf8))

## [0.160.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.160.0...v0.160.1) (2026-12-31)


### Bug Fixes

* **deps:** update mssql-jdbc to 12.8.2.jre11 ([#1220](https://github.com/jpe-ansible/ansible-splunk/issues/1220)) ([2b6d03c](https://github.com/jpe-ansible/ansible-splunk/commit/2b6d03cd5b2e68ce9dcf8c9d06731cb49ca55a87))

## [0.160.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.159.0...v0.160.0) (2026-12-31)


### Features

* **apps:** mirror the Splunk Supporting Add-on for Active Directory ([#1217](https://github.com/jpe-ansible/ansible-splunk/issues/1217)) ([f030a79](https://github.com/jpe-ansible/ansible-splunk/commit/f030a7940dd35da5453bf9e401a923c82d3ba695))
* **apps:** update the homelab alerts to v0.62.0 ([#1219](https://github.com/jpe-ansible/ansible-splunk/issues/1219)) ([223cee4](https://github.com/jpe-ansible/ansible-splunk/commit/223cee4de8677219698a463ef449fcea026d063d))
* **baseline:** give the Splunk guests time, metrics and log forwarding ([#1200](https://github.com/jpe-ansible/ansible-splunk/issues/1200)) ([32e2908](https://github.com/jpe-ansible/ansible-splunk/commit/32e2908da9da8920dc05b2b88cac06000a2411e9))

## [0.159.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.158.1...v0.159.0) (2026-12-31)


### Features

* **indexes:** keep the audit indexes for three years ([#1215](https://github.com/jpe-ansible/ansible-splunk/issues/1215)) ([b5b80d2](https://github.com/jpe-ansible/ansible-splunk/commit/b5b80d2e87030d5fb72290eed1670a0698cf8c56))
* **splunk:** run each part of the role by its tag ([#1208](https://github.com/jpe-ansible/ansible-splunk/issues/1208)) ([b108308](https://github.com/jpe-ansible/ansible-splunk/commit/b108308b4f737034336496a06f524a84835d236a))

## [0.158.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.158.0...v0.158.1) (2026-12-31)


### Performance

* **splunkbase:** ask for each object's tags once ([#1206](https://github.com/jpe-ansible/ansible-splunk/issues/1206)) ([087db50](https://github.com/jpe-ansible/ansible-splunk/commit/087db50e03584fc9626b1cf1654b102f731d633e))

## [0.158.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.157.2...v0.158.0) (2026-12-31)


### Features

* **indexes:** keep the audit indexes for 400 days ([#1212](https://github.com/jpe-ansible/ansible-splunk/issues/1212)) ([6c2b56d](https://github.com/jpe-ansible/ansible-splunk/commit/6c2b56d9ca4effe6eb86ab8b535b1f30ec35c107))

## [0.157.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.157.1...v0.157.2) (2026-12-30)


### Bug Fixes

* **deps:** install the splunk.splunk role by commit ([#1209](https://github.com/jpe-ansible/ansible-splunk/issues/1209)) ([8e2703c](https://github.com/jpe-ansible/ansible-splunk/commit/8e2703c6afe8bccc45b25bca69e5643f208f9b6c))

## [0.157.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.157.0...v0.157.1) (2026-12-30)


### Bug Fixes

* **deps:** update splunk-homelab-alerts to v0.59.1 ([#1205](https://github.com/jpe-ansible/ansible-splunk/issues/1205)) ([2d759b5](https://github.com/jpe-ansible/ansible-splunk/commit/2d759b56292d86eb72a8b0e98ae58da671c9890c))

## [0.157.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.8...v0.157.0) (2026-12-30)


### Features

* **splunk:** renew a published token before it ends ([#1203](https://github.com/jpe-ansible/ansible-splunk/issues/1203)) ([5b97373](https://github.com/jpe-ansible/ansible-splunk/commit/5b97373224e335d1540595b95c6aae4c28b94d38))

## [0.156.8](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.7...v0.156.8) (2026-12-30)


### Bug Fixes

* **deps:** update splunk-homelab-alerts to v0.58.0 ([#1201](https://github.com/jpe-ansible/ansible-splunk/issues/1201)) ([e45ea83](https://github.com/jpe-ansible/ansible-splunk/commit/e45ea83b464236801b2c51325c97f278b10df481))

## [0.156.7](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.6...v0.156.7) (2026-12-29)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.57.0 ([#1197](https://github.com/jpe-ansible/ansible-splunk/issues/1197)) ([5b40452](https://github.com/jpe-ansible/ansible-splunk/commit/5b40452e0c302635d50621b357e3145fbc1b6b7f))

## [0.156.6](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.5...v0.156.6) (2026-12-29)


### Bug Fixes

* **splunk_docker:** link every alert to the public web address ([#1195](https://github.com/jpe-ansible/ansible-splunk/issues/1195)) ([5a1c419](https://github.com/jpe-ansible/ansible-splunk/commit/5a1c419f53fb12ddba719598e9f8562ced8b1364))

## [0.156.5](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.4...v0.156.5) (2026-12-29)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.56.0 ([#1192](https://github.com/jpe-ansible/ansible-splunk/issues/1192)) ([a1c18a9](https://github.com/jpe-ansible/ansible-splunk/commit/a1c18a98c3173a5894b2d2499b28df94cadaf2e6))

## [0.156.4](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.3...v0.156.4) (2026-12-28)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.55.0 ([#1190](https://github.com/jpe-ansible/ansible-splunk/issues/1190)) ([cbc71e6](https://github.com/jpe-ansible/ansible-splunk/commit/cbc71e65cbd95121dbb2dca8fa736973b9a17ecd))

## [0.156.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.2...v0.156.3) (2026-12-28)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.54.0 ([#1188](https://github.com/jpe-ansible/ansible-splunk/issues/1188)) ([35507f3](https://github.com/jpe-ansible/ansible-splunk/commit/35507f3a0d4ce178589c1585cdb883e674526e4d))

## [0.156.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.1...v0.156.2) (2026-12-28)


### Bug Fixes

* **splunk_docker:** share the public web address with every alert ([#1185](https://github.com/jpe-ansible/ansible-splunk/issues/1185)) ([4028067](https://github.com/jpe-ansible/ansible-splunk/commit/4028067c33b207d36a1231bda25dd93d0816fc41))

## [0.156.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.156.0...v0.156.1) (2026-12-28)


### Bug Fixes

* **splunk_docker:** take every alert rule from the alert app ([17f542b](https://github.com/jpe-ansible/ansible-splunk/commit/17f542b79321708bf322455dea5748568400a24e))

## [0.156.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.155.0...v0.156.0) (2026-12-28)


### Features

* **splunkbase:** mirror add-ons with the key of their bucket ([#1178](https://github.com/jpe-ansible/ansible-splunk/issues/1178)) ([780caa9](https://github.com/jpe-ansible/ansible-splunk/commit/780caa9466fbbf75d53838dec1d5d85f6b4dc4f4))


### Bug Fixes

* **renovate:** track every version pin ([#1180](https://github.com/jpe-ansible/ansible-splunk/issues/1180)) ([a77aca1](https://github.com/jpe-ansible/ansible-splunk/commit/a77aca18e6a668d803d5d4cebdbe444e427b3d65))

## [0.155.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.154.0...v0.155.0) (2026-12-28)


### Features

* **alerts:** leave the delivery of the alert app to the app ([#1174](https://github.com/jpe-ansible/ansible-splunk/issues/1174)) ([52a347b](https://github.com/jpe-ansible/ansible-splunk/commit/52a347b2ab1406aafc9ae82c20a40515f37f17a5))

## [0.154.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.153.1...v0.154.0) (2026-12-27)


### Features

* **splunk_docker:** install CriblVision ([#1176](https://github.com/jpe-ansible/ansible-splunk/issues/1176)) ([ddc89b9](https://github.com/jpe-ansible/ansible-splunk/commit/ddc89b9151b05b67a6479741d8d703fa9788b587))

## [0.153.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.153.0...v0.153.1) (2026-12-27)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.47.2 ([#1172](https://github.com/jpe-ansible/ansible-splunk/issues/1172)) ([bd7d1cd](https://github.com/jpe-ansible/ansible-splunk/commit/bd7d1cd83f7a1a63ac667c1a4a6a74f739fb7e1f))

## [0.153.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.152.2...v0.153.0) (2026-12-27)


### Features

* **splunk_docker:** send packaged alerts to the topic of their level ([#1168](https://github.com/jpe-ansible/ansible-splunk/issues/1168)) ([c33728b](https://github.com/jpe-ansible/ansible-splunk/commit/c33728b66dc60992160359f5d5ee1b1a31437a93))

## [0.152.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.152.1...v0.152.2) (2026-12-27)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.47.1 ([#1169](https://github.com/jpe-ansible/ansible-splunk/issues/1169)) ([665df4a](https://github.com/jpe-ansible/ansible-splunk/commit/665df4a6d7bc7d407cca9fb4c1490b3d25338e57))

## [0.152.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.152.0...v0.152.1) (2026-12-27)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.47.0 ([#1165](https://github.com/jpe-ansible/ansible-splunk/issues/1165)) ([fa3c5f4](https://github.com/jpe-ansible/ansible-splunk/commit/fa3c5f41ec2004627871d3626a788cf057f51108))

## [0.152.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.151.5...v0.152.0) (2026-12-27)


### Features

* **splunk_docker:** accept a second shared HEC token ([#1163](https://github.com/jpe-ansible/ansible-splunk/issues/1163)) ([e57e91b](https://github.com/jpe-ansible/ansible-splunk/commit/e57e91b4078ae19d6c44f42bde7ae6c9b0348169))

## [0.151.5](https://github.com/jpe-ansible/ansible-splunk/compare/v0.151.4...v0.151.5) (2026-12-27)


### Bug Fixes

* **splunk_docker:** delete the passwd copy after the accounts are back ([#1161](https://github.com/jpe-ansible/ansible-splunk/issues/1161)) ([8ac3602](https://github.com/jpe-ansible/ansible-splunk/commit/8ac3602506921e7a3de9e8f8f94e03239d5be25d))

## [0.151.4](https://github.com/jpe-ansible/ansible-splunk/compare/v0.151.3...v0.151.4) (2026-12-27)


### Bug Fixes

* **inventory:** read OpenBao with Ansible's own Python ([#1159](https://github.com/jpe-ansible/ansible-splunk/issues/1159)) ([9fa4e97](https://github.com/jpe-ansible/ansible-splunk/commit/9fa4e978765c3481ae902ed8c11820cae54dcf1d))

## [0.151.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.151.2...v0.151.3) (2026-12-27)


### Bug Fixes

* **deps:** take every collection from its source repository ([#1157](https://github.com/jpe-ansible/ansible-splunk/issues/1157)) ([ad94b32](https://github.com/jpe-ansible/ansible-splunk/commit/ad94b32a43007411d096ae23b27d0ecfb94b1cb3))
* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.46.1 ([#1156](https://github.com/jpe-ansible/ansible-splunk/issues/1156)) ([d5e1b67](https://github.com/jpe-ansible/ansible-splunk/commit/d5e1b67febb969f95de16372ca032bf927815bcf))
* read the Splunk admin password from its own OpenBao path ([#1155](https://github.com/jpe-ansible/ansible-splunk/issues/1155)) ([c24dc93](https://github.com/jpe-ansible/ansible-splunk/commit/c24dc93187a1f00dd9920eaa07827de339658837))

## [0.151.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.151.1...v0.151.2) (2026-12-26)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.46.0 ([#1152](https://github.com/jpe-ansible/ansible-splunk/issues/1152)) ([75f5b53](https://github.com/jpe-ansible/ansible-splunk/commit/75f5b532e939171ae494a5fdfcb71e0c23c56bef))

## [0.151.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.151.0...v0.151.1) (2026-12-25)


### Bug Fixes

* **deps:** update splunk-homelab-alerts to v0.45.0 ([#1149](https://github.com/jpe-ansible/ansible-splunk/issues/1149)) ([fb5c426](https://github.com/jpe-ansible/ansible-splunk/commit/fb5c42674d1bd66f28e86bb871c9beafdfde233f))

## [0.151.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.150.2...v0.151.0) (2026-12-25)


### Features

* **splunk_docker:** let an alert's row ask for a ticket of its own ([#1147](https://github.com/jpe-ansible/ansible-splunk/issues/1147)) ([51fa66a](https://github.com/jpe-ansible/ansible-splunk/commit/51fa66a8e6f5f6afcf9282e9906f564e8a536259))

## [0.150.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.150.1...v0.150.2) (2026-12-25)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.43.0 ([#1144](https://github.com/jpe-ansible/ansible-splunk/issues/1144)) ([ea70a2a](https://github.com/jpe-ansible/ansible-splunk/commit/ea70a2affa6331e7f203f354021fcc0b86d25715))

## [0.150.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.150.0...v0.150.1) (2026-12-25)


### Bug Fixes

* **alerting:** send short, relevant alert messages to the hub ([#1142](https://github.com/jpe-ansible/ansible-splunk/issues/1142)) ([cc48b2f](https://github.com/jpe-ansible/ansible-splunk/commit/cc48b2fbb664b0a1ae2217c74b28790b6ad2a0d0))

## [0.150.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.7...v0.150.0) (2026-12-25)


### Features

* name the finding behind each line of the alert digest ([#1136](https://github.com/jpe-ansible/ansible-splunk/issues/1136)) ([32eab84](https://github.com/jpe-ansible/ansible-splunk/commit/32eab842c5b1699f88c6788258472813791800cd))
* **splunk_docker:** name the finding in the 12 hour alert digest ([32eab84](https://github.com/jpe-ansible/ansible-splunk/commit/32eab842c5b1699f88c6788258472813791800cd))

## [0.149.7](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.6...v0.149.7) (2026-12-24)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.42.0 ([#1137](https://github.com/jpe-ansible/ansible-splunk/issues/1137)) ([eda7bfd](https://github.com/jpe-ansible/ansible-splunk/commit/eda7bfde0e5b47e2f34ffe55555b81809191f49a))

## [0.149.6](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.5...v0.149.6) (2026-12-24)


### Bug Fixes

* **splunk_docker:** keep the files an add-on wrote itself during an upgrade ([#1133](https://github.com/jpe-ansible/ansible-splunk/issues/1133)) ([78d4766](https://github.com/jpe-ansible/ansible-splunk/commit/78d4766ce35c7b7348752afe011f9a28d41d5243))

## [0.149.5](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.4...v0.149.5) (2026-12-24)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.40.2 ([#1131](https://github.com/jpe-ansible/ansible-splunk/issues/1131)) ([fe0927b](https://github.com/jpe-ansible/ansible-splunk/commit/fe0927be34982de844da6632079d891040025c6d))

## [0.149.4](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.3...v0.149.4) (2026-12-24)


### Bug Fixes

* **splunk_docker:** look up the store's address in a dry run too ([#1129](https://github.com/jpe-ansible/ansible-splunk/issues/1129)) ([a51dc85](https://github.com/jpe-ansible/ansible-splunk/commit/a51dc8549f34861f7c5d6c82e3e0f595b118f04e))

## [0.149.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.2...v0.149.3) (2026-12-24)


### Bug Fixes

* **deps:** update dependency jacobpevans/splunk-homelab-alerts to v0.40.1 ([#1127](https://github.com/jpe-ansible/ansible-splunk/issues/1127)) ([0e24006](https://github.com/jpe-ansible/ansible-splunk/commit/0e24006ad03096e020b3c6bb27ef83543ea085de))

## [0.149.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.1...v0.149.2) (2026-12-24)


### Bug Fixes

* **splunk_docker:** keep an app and its settings when an upgrade fails ([#1125](https://github.com/jpe-ansible/ansible-splunk/issues/1125)) ([4b3cc16](https://github.com/jpe-ansible/ansible-splunk/commit/4b3cc16f5f23ef4f1e2be6586144dc110463d7b4))

## [0.149.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.149.0...v0.149.1) (2026-12-24)


### Bug Fixes

* **alerts:** name the rule that closed an alert in its recovered message ([#1123](https://github.com/jpe-ansible/ansible-splunk/issues/1123)) ([e28ed93](https://github.com/jpe-ansible/ansible-splunk/commit/e28ed93ff11975d272aaafcdd0db64233cf9ee45))

## [0.149.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.148.2...v0.149.0) (2026-12-24)


### Features

* **ci:** remove the unused agent jobs ([#1121](https://github.com/jpe-ansible/ansible-splunk/issues/1121)) ([2830262](https://github.com/jpe-ansible/ansible-splunk/commit/283026246b513d6fbcd9b095b1f89804ba20ddfa))

## [0.148.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.148.1...v0.148.2) (2026-12-24)


### Bug Fixes

* **deps:** release every splunk-homelab-alerts update ([#1119](https://github.com/jpe-ansible/ansible-splunk/issues/1119)) ([8986ecd](https://github.com/jpe-ansible/ansible-splunk/commit/8986ecd9d465191c72f7adb88bd81196e1e0fae6))

## [0.148.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.148.0...v0.148.1) (2026-12-24)


### Bug Fixes

* **sync:** download Splunkbase packages without an option get_url refuses ([#1116](https://github.com/jpe-ansible/ansible-splunk/issues/1116)) ([264696f](https://github.com/jpe-ansible/ansible-splunk/commit/264696f02e73eb5d6c6e4b6e118f4fc8a72b0859))

## [0.148.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.147.0...v0.148.0) (2026-12-24)


### Features

* **splunk:** mirror the Dynatrace add-on without installing it ([#1114](https://github.com/jpe-ansible/ansible-splunk/issues/1114)) ([42fd65f](https://github.com/jpe-ansible/ansible-splunk/commit/42fd65f6ff634c8ab4beb65944141b02fa61a235))

## [0.147.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.146.6...v0.147.0) (2026-12-23)


### Features

* **alerting:** send recovered alerts with a resolved mark ([#1111](https://github.com/jpe-ansible/ansible-splunk/issues/1111)) ([2b19ac5](https://github.com/jpe-ansible/ansible-splunk/commit/2b19ac5f71fc920f22e06b608fd0b395ba2b2c1b))

## [0.146.6](https://github.com/jpe-ansible/ansible-splunk/compare/v0.146.5...v0.146.6) (2026-12-23)


### Bug Fixes

* **deps:** use splunk-homelab-alerts v0.37.0 ([#1108](https://github.com/jpe-ansible/ansible-splunk/issues/1108)) ([4c46fd2](https://github.com/jpe-ansible/ansible-splunk/commit/4c46fd26b33dd64d9772d902987c60d92f006190))

## [0.146.5](https://github.com/jpe-ansible/ansible-splunk/compare/v0.146.4...v0.146.5) (2026-12-23)


### Bug Fixes

* **alerts:** keep each Hermes alert once and remove retired add-ons ([#1081](https://github.com/jpe-ansible/ansible-splunk/issues/1081)) ([dcbfcff](https://github.com/jpe-ansible/ansible-splunk/commit/dcbfcffa89a219efd76705d928c682b99f388d5d))

## [0.146.4](https://github.com/jpe-ansible/ansible-splunk/compare/v0.146.3...v0.146.4) (2026-12-23)


### Bug Fixes

* **deps:** use splunk-homelab-alerts v0.36.0 ([#1104](https://github.com/jpe-ansible/ansible-splunk/issues/1104)) ([3a7d33d](https://github.com/jpe-ansible/ansible-splunk/commit/3a7d33d54d6f6e156b792571f480e9d888cf8da8))

## [0.146.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.146.2...v0.146.3) (2026-12-23)


### Bug Fixes

* **alerts:** give the guest backup rule a 56 hour window ([#1102](https://github.com/jpe-ansible/ansible-splunk/issues/1102)) ([df2f34f](https://github.com/jpe-ansible/ansible-splunk/commit/df2f34f0f12b34a8cda1b4da3c88c69fe892210f))
* **indexes:** bind the GenAI app's other indexes to the hot/warm volume ([#1101](https://github.com/jpe-ansible/ansible-splunk/issues/1101)) ([e52abfe](https://github.com/jpe-ansible/ansible-splunk/commit/e52abfe7fd0e723be1accbf24ccb25ef21020d66))
* **sync:** log in to Splunkbase through Splunk's login service ([#1100](https://github.com/jpe-ansible/ansible-splunk/issues/1100)) ([bbc8673](https://github.com/jpe-ansible/ansible-splunk/commit/bbc8673d11cfe393425a5960083b05ab0b4eb92e))

## [0.146.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.146.1...v0.146.2) (2026-12-23)


### Bug Fixes

* name every fired rule in the 12-hour alert digest ([#1095](https://github.com/jpe-ansible/ansible-splunk/issues/1095)) ([53649ea](https://github.com/jpe-ansible/ansible-splunk/commit/53649ea4759906f7439c71b743c83dc5359512fe))

## [0.146.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.146.0...v0.146.1) (2026-12-22)


### Bug Fixes

* count only kernel lines in the ZFS stall alert ([#1093](https://github.com/jpe-ansible/ansible-splunk/issues/1093)) ([ec857bf](https://github.com/jpe-ansible/ansible-splunk/commit/ec857bfe8ecc0b6aa5943dfe61f1940b8dcc46b6))

## [0.146.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.145.0...v0.146.0) (2026-12-22)


### Features

* **ai:** install this repository's skills with Agent Package Manager ([#1077](https://github.com/jpe-ansible/ansible-splunk/issues/1077)) ([465cf9c](https://github.com/jpe-ansible/ansible-splunk/commit/465cf9c65a550f4d1a9a35677e11e7d0f380cab3))
* keep the rawdata of frozen buckets in a local folder ([#1091](https://github.com/jpe-ansible/ansible-splunk/issues/1091)) ([3488fe6](https://github.com/jpe-ansible/ansible-splunk/commit/3488fe6bdeea93df48a0acf05cd91bfe6b10c917))


### Bug Fixes

* **deps:** use splunk-homelab-alerts v0.35.2 ([#1090](https://github.com/jpe-ansible/ansible-splunk/issues/1090)) ([8cd3379](https://github.com/jpe-ansible/ansible-splunk/commit/8cd3379959abc6fbbe5f038ef7d2cce273fced51))

## [0.145.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.9...v0.145.0) (2026-12-22)


### Features

* alert when a search of the alert apps ends with an error ([#1085](https://github.com/jpe-ansible/ansible-splunk/issues/1085)) ([8e3e6b0](https://github.com/jpe-ansible/ansible-splunk/commit/8e3e6b09c369fb4561304200cf213e18806fb2d0))
* send severity 5 alerts of the packaged app to the critical topic ([#1088](https://github.com/jpe-ansible/ansible-splunk/issues/1088)) ([c94f4ec](https://github.com/jpe-ansible/ansible-splunk/commit/c94f4ec9367a01f449fbd49a480d99a739e51ac7))


### Bug Fixes

* **deps:** use splunk-homelab-alerts v0.35.1 ([#1086](https://github.com/jpe-ansible/ansible-splunk/issues/1086)) ([0d2035d](https://github.com/jpe-ansible/ansible-splunk/commit/0d2035dbe6ef5034f4a3dacca578d48ffb2b2936))

## [0.144.9](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.8...v0.144.9) (2026-12-22)


### Bug Fixes

* **alerts:** page once per backlog of slow jobs ([#1076](https://github.com/jpe-ansible/ansible-splunk/issues/1076)) ([34e8add](https://github.com/jpe-ansible/ansible-splunk/commit/34e8add12eb34ff2652570735f7009e9d61045e8))

## [0.144.8](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.7...v0.144.8) (2026-12-22)


### Bug Fixes

* **deps:** use splunk-homelab-alerts v0.32.1 ([#1074](https://github.com/jpe-ansible/ansible-splunk/issues/1074)) ([b683eb4](https://github.com/jpe-ansible/ansible-splunk/commit/b683eb4752962e8cbba9cb0c310f2d22199324e9))

## [0.144.7](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.6...v0.144.7) (2026-12-21)


### Bug Fixes

* **splunk:** download pinned add-ons on the controller ([#1072](https://github.com/jpe-ansible/ansible-splunk/issues/1072)) ([39914f8](https://github.com/jpe-ansible/ansible-splunk/commit/39914f83e7e652d4600593cf3459db7018344c6a))

## [0.144.6](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.5...v0.144.6) (2026-12-21)


### Bug Fixes

* **splunk:** keep a template comment out of the saved searches ([#1069](https://github.com/jpe-ansible/ansible-splunk/issues/1069)) ([c3b3100](https://github.com/jpe-ansible/ansible-splunk/commit/c3b3100dd976a572938ee953cc632aea7b6da89d))

## [0.144.5](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.4...v0.144.5) (2026-12-21)


### Bug Fixes

* **splunk:** pin the JDBC driver checksum ([#1068](https://github.com/jpe-ansible/ansible-splunk/issues/1068)) ([911540d](https://github.com/jpe-ansible/ansible-splunk/commit/911540d46c7d8db94edc2ffc269e4f9eafa1cbde))
* **splunk:** retry the image pull while the cache fills ([#1067](https://github.com/jpe-ansible/ansible-splunk/issues/1067)) ([c49f929](https://github.com/jpe-ansible/ansible-splunk/commit/c49f929a2a22ea65b443b28f63d722180111bc05))

## [0.144.4](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.3...v0.144.4) (2026-12-21)


### Bug Fixes

* **splunk_docker:** pull images through the registry cache ([#1065](https://github.com/jpe-ansible/ansible-splunk/issues/1065)) ([161f1ae](https://github.com/jpe-ansible/ansible-splunk/commit/161f1ae497ee3c7569be7fe18ab178c89282de65))

## [0.144.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.2...v0.144.3) (2026-12-21)


### Bug Fixes

* **splunk_docker:** run the archive login with the controller Python ([#1063](https://github.com/jpe-ansible/ansible-splunk/issues/1063)) ([91d6773](https://github.com/jpe-ansible/ansible-splunk/commit/91d67731d65d8923f46025cca8ab58306e04a5dc))

## [0.144.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.1...v0.144.2) (2026-12-21)


### Bug Fixes

* **ntp:** use the inventory nodes as time servers by default ([#1061](https://github.com/jpe-ansible/ansible-splunk/issues/1061)) ([cc3252a](https://github.com/jpe-ansible/ansible-splunk/commit/cc3252a734b8054855d71b898ebdbea8d5f5d75d))

## [0.144.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.144.0...v0.144.1) (2026-12-20)


### Bug Fixes

* **site:** route Splunk package installs through the shared cache client ([#1056](https://github.com/jpe-ansible/ansible-splunk/issues/1056)) ([f3a9af5](https://github.com/jpe-ansible/ansible-splunk/commit/f3a9af5957aba227a9aa9a872358cacac4b254b2))
* **site:** route the Splunk host's apt through the shared cache client ([f3a9af5](https://github.com/jpe-ansible/ansible-splunk/commit/f3a9af5957aba227a9aa9a872358cacac4b254b2))

## [0.144.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.143.2...v0.144.0) (2026-12-20)


### Features

* **splunk_docker:** enable the agent-eval report and its index ([#1053](https://github.com/jpe-ansible/ansible-splunk/issues/1053)) ([9387d31](https://github.com/jpe-ansible/ansible-splunk/commit/9387d311f457e694e0d16ac5294b8813d04bff83))

## [0.143.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.143.1...v0.143.2) (2026-12-19)


### Bug Fixes

* **jinja:** write the release-version backreference with one backslash ([#1050](https://github.com/jpe-ansible/ansible-splunk/issues/1050)) ([a1309bf](https://github.com/jpe-ansible/ansible-splunk/commit/a1309bf8e3cc2bcbed5e1c3f1f1ba478259a1e64))

## [0.143.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.143.0...v0.143.1) (2026-12-19)


### Bug Fixes

* **ci:** drop the label trigger the event policy blocks ([#1046](https://github.com/jpe-ansible/ansible-splunk/issues/1046)) ([1f567b0](https://github.com/jpe-ansible/ansible-splunk/commit/1f567b088f9f7fb70c71725e74e60c7b9f4b5214))

## [0.143.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.142.1...v0.143.0) (2026-12-19)


### Features

* **agent:** opencode-qwen run j-4ebbc35a4aa864b2 ([0b77e14](https://github.com/jpe-ansible/ansible-splunk/commit/0b77e14d3ae30e2356fa13b94685c763ba011d95))
* **indexes:** add agent_evals index ([#1047](https://github.com/jpe-ansible/ansible-splunk/issues/1047)) ([0b77e14](https://github.com/jpe-ansible/ansible-splunk/commit/0b77e14d3ae30e2356fa13b94685c763ba011d95))

## [0.142.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.142.0...v0.142.1) (2026-12-19)


### Bug Fixes

* **splunk:** pin homelab alerts app v0.30.0 ([#1044](https://github.com/jpe-ansible/ansible-splunk/issues/1044)) ([9474570](https://github.com/jpe-ansible/ansible-splunk/commit/94745700e3f365f9daebd4643773ec6d869d192f))

## [0.142.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.141.0...v0.142.0) (2026-12-14)


### Features

* **alerting:** page severity-5 alerts to the hub critical topic ([#1041](https://github.com/jpe-ansible/ansible-splunk/issues/1041)) ([8e571e8](https://github.com/jpe-ansible/ansible-splunk/commit/8e571e8d9dede0898fa7935a9126cd9d32cbb3dd))

## [0.141.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.140.0...v0.141.0) (2026-12-14)


### Features

* **alerts:** page when a Terrakube job stays pending or running for 5 minutes ([#1039](https://github.com/jpe-ansible/ansible-splunk/issues/1039)) ([a051746](https://github.com/jpe-ansible/ansible-splunk/commit/a05174698b97f9798bae8eeab1618cafb2c1e43e))

## [0.140.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.139.0...v0.140.0) (2026-12-14)


### Features

* **sync:** record Splunkbase support tier and popularity in the mirror manifest ([#1037](https://github.com/jpe-ansible/ansible-splunk/issues/1037)) ([76e31e5](https://github.com/jpe-ansible/ansible-splunk/commit/76e31e551207647fb4d4b71b784258fc9f87daf1))

## [0.139.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.138.3...v0.139.0) (2026-12-14)


### Features

* **sync:** mirror Splunkbase apps through the v2 API ([#1033](https://github.com/jpe-ansible/ansible-splunk/issues/1033)) ([384e03f](https://github.com/jpe-ansible/ansible-splunk/commit/384e03f62c70e07d3cc17c02d2b331bc4e09edd8))

## [0.138.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.138.2...v0.138.3) (2026-12-14)


### Bug Fixes

* **splunk_docker:** bound frozen archive uploads ([cc3c6cf](https://github.com/jpe-ansible/ansible-splunk/commit/cc3c6cf043c15093d9b1d96723a502184534ab98))
* **splunk_docker:** bound frozen-archive uploads and lower their concurrency ([#1030](https://github.com/jpe-ansible/ansible-splunk/issues/1030)) ([cc3c6cf](https://github.com/jpe-ansible/ansible-splunk/commit/cc3c6cf043c15093d9b1d96723a502184534ab98))

## [0.138.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.138.1...v0.138.2) (2026-12-12)


### Bug Fixes

* **ci:** run the merge gate on every result ([#1026](https://github.com/jpe-ansible/ansible-splunk/issues/1026)) ([e684a78](https://github.com/jpe-ansible/ansible-splunk/commit/e684a783458a38bd60b8aaeff861be90f1a8f025))

## [0.138.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.138.0...v0.138.1) (2026-12-12)


### Bug Fixes

* **splunk_docker:** run daemon log caps with --tags docker_daemon ([#1024](https://github.com/jpe-ansible/ansible-splunk/issues/1024)) ([a8dcd3f](https://github.com/jpe-ansible/ansible-splunk/commit/a8dcd3fb2dc79762e08e25f4a59f90dfff5a3b94))

## [0.138.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.137.1...v0.138.0) (2026-12-12)


### Features

* **splunk_docker:** run daemon log caps with --tags docker_daemon ([#1019](https://github.com/jpe-ansible/ansible-splunk/issues/1019)) ([e2b98e6](https://github.com/jpe-ansible/ansible-splunk/commit/e2b98e62e62f0269c02175ad97fc71f210d9db00))

## [0.137.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.137.0...v0.137.1) (2026-12-11)


### Bug Fixes

* **splunk_docker:** send the exemption report through status delivery only ([#1021](https://github.com/jpe-ansible/ansible-splunk/issues/1021)) ([13b58e5](https://github.com/jpe-ansible/ansible-splunk/commit/13b58e5b26299418ed7bdd8458247d0a384318a3))

## [0.137.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.136.0...v0.137.0) (2026-12-11)


### Features

* **agent:** zcode run j-337d400d8d893f68 ([498aa1b](https://github.com/jpe-ansible/ansible-splunk/commit/498aa1bd206092e646c16c52eac90caedf68923d))
* **splunk_docker:** run daemon log caps with --tags docker_daemon ([#1017](https://github.com/jpe-ansible/ansible-splunk/issues/1017)) ([498aa1b](https://github.com/jpe-ansible/ansible-splunk/commit/498aa1bd206092e646c16c52eac90caedf68923d))

## [0.136.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.135.0...v0.136.0) (2026-12-11)


### Features

* **splunk_docker:** alert on coldToFrozenScript freeze failures ([#1015](https://github.com/jpe-ansible/ansible-splunk/issues/1015)) ([6ad3b9d](https://github.com/jpe-ansible/ansible-splunk/commit/6ad3b9d0b2df080e8afd262a307cfd09ea1e345b))

## [0.135.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.134.3...v0.135.0) (2026-12-11)


### Features

* **splunk_docker:** cap Docker daemon container logs with json-file defaults ([#1013](https://github.com/jpe-ansible/ansible-splunk/issues/1013)) ([00b5788](https://github.com/jpe-ansible/ansible-splunk/commit/00b578864963f18d13d3488a3676892d6b4bc1cc))

## [0.134.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.134.2...v0.134.3) (2026-12-11)


### Bug Fixes

* **splunk_host_guard:** accept a fresh data disk and resolve data paths before trusting them ([#1011](https://github.com/jpe-ansible/ansible-splunk/issues/1011)) ([d5609a5](https://github.com/jpe-ansible/ansible-splunk/commit/d5609a5472db2134eda6e158df5ad35378c86eb0))

## [0.134.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.134.1...v0.134.2) (2026-12-11)


### Bug Fixes

* **splunk_host_guard:** require each Splunk data path to sit off the root filesystem ([#1009](https://github.com/jpe-ansible/ansible-splunk/issues/1009)) ([e734d8b](https://github.com/jpe-ansible/ansible-splunk/commit/e734d8bd6ff5aa62fb0635df6faded4541c618f2))

## [0.134.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.134.0...v0.134.1) (2026-12-10)


### Bug Fixes

* **splunk_docker:** install the archive extractor without refreshing the apt cache ([#1007](https://github.com/jpe-ansible/ansible-splunk/issues/1007)) ([35452f8](https://github.com/jpe-ansible/ansible-splunk/commit/35452f85743be06183346618fe25095f020b334f))

## [0.134.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.133.0...v0.134.0) (2026-12-10)


### Features

* **splunk_host_guard:** keep Docker down until every Splunk index disk is mounted ([#1005](https://github.com/jpe-ansible/ansible-splunk/issues/1005)) ([470ebbc](https://github.com/jpe-ansible/ansible-splunk/commit/470ebbc92374a007d1e52c9c4d97279a253d1c03))

## [0.133.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.132.1...v0.133.0) (2026-12-10)


### Features

* **splunk_docker:** run the frozen-bucket archive as its own converge unit ([#1003](https://github.com/jpe-ansible/ansible-splunk/issues/1003)) ([1d6222a](https://github.com/jpe-ansible/ansible-splunk/commit/1d6222a70ed06001d3a75c4bd745168009e19814))


### Bug Fixes

* **splunk_docker:** cap every container's log size ([a4f4ce3](https://github.com/jpe-ansible/ansible-splunk/commit/a4f4ce315e7c687a876323cdb6e85ab0455fafcf))
* **splunk_docker:** cap the container log size ([#1002](https://github.com/jpe-ansible/ansible-splunk/issues/1002)) ([a4f4ce3](https://github.com/jpe-ansible/ansible-splunk/commit/a4f4ce315e7c687a876323cdb6e85ab0455fafcf))

## [0.132.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.132.0...v0.132.1) (2026-12-10)


### Bug Fixes

* **splunk_docker:** pass the archive copy destination as a directory ([#1000](https://github.com/jpe-ansible/ansible-splunk/issues/1000)) ([971429d](https://github.com/jpe-ansible/ansible-splunk/commit/971429dbf78dd0d1a1ee6924a1cc127c18a74a51))

## [0.132.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.131.6...v0.132.0) (2026-12-09)


### Features

* **ci:** start the pull request fixer by label or Run workflow ([#989](https://github.com/jpe-ansible/ansible-splunk/issues/989)) ([8caf69b](https://github.com/jpe-ansible/ansible-splunk/commit/8caf69b96ac0905966a83506e900409cd25551c2))

## [0.131.6](https://github.com/jpe-ansible/ansible-splunk/compare/v0.131.5...v0.131.6) (2026-12-07)


### Bug Fixes

* **splunk_docker:** post the licence pace alert once per day per stage ([#996](https://github.com/jpe-ansible/ansible-splunk/issues/996)) ([3bb8073](https://github.com/jpe-ansible/ansible-splunk/commit/3bb8073bd596c4beb8199b76f7a53f12a63dcfa2))

## [0.131.5](https://github.com/jpe-ansible/ansible-splunk/compare/v0.131.4...v0.131.5) (2026-12-07)


### Bug Fixes

* **splunk_docker:** load extra add-on entries from the environment ([#994](https://github.com/jpe-ansible/ansible-splunk/issues/994)) ([9c39277](https://github.com/jpe-ansible/ansible-splunk/commit/9c3927786430395a222c6d9f6b9ad89ae03c9843))

## [0.131.4](https://github.com/jpe-ansible/ansible-splunk/compare/v0.131.3...v0.131.4) (2026-12-07)


### Bug Fixes

* describe an unpublished third-party integration by role ([#992](https://github.com/jpe-ansible/ansible-splunk/issues/992)) ([f6f1490](https://github.com/jpe-ansible/ansible-splunk/commit/f6f1490eeaaefd9677c190870e88fdddb7f5a2a7))

## [0.131.3](https://github.com/jpe-ansible/ansible-splunk/compare/v0.131.2...v0.131.3) (2026-12-07)


### Bug Fixes

* **splunk_docker:** fire the licence pace alert at 80 percent of the daily quota ([#990](https://github.com/jpe-ansible/ansible-splunk/issues/990)) ([05de23f](https://github.com/jpe-ansible/ansible-splunk/commit/05de23f90aed201d83aa8f45ccb52eadeec7ffdb))

## [0.131.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.131.1...v0.131.2) (2026-12-06)


### Bug Fixes

* **ci:** call cc-ci-fix at floating v2 ([#985](https://github.com/jpe-ansible/ansible-splunk/issues/985)) ([617be9c](https://github.com/jpe-ansible/ansible-splunk/commit/617be9c073cb0879c0ebf43235551e38370c08ad))

## [0.131.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.131.0...v0.131.1) (2026-12-06)


### Bug Fixes

* **ci:** call agent-platform-conformance at floating v1 ([#983](https://github.com/jpe-ansible/ansible-splunk/issues/983)) ([5c1bab8](https://github.com/jpe-ansible/ansible-splunk/commit/5c1bab8de4970cd20d595543a7a594a2f8eb58f0))

## [0.131.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.130.0...v0.131.0) (2026-12-04)


### Features

* **agent:** zcode run j-d15d0b715660faa5 ([aa05084](https://github.com/jpe-ansible/ansible-splunk/commit/aa050840f4c9010367ba2dab753b01b0ae6f38f9))


### Bug Fixes

* point homelab-contracts references at jpe-ansible ([#966](https://github.com/jpe-ansible/ansible-splunk/issues/966)) ([aa05084](https://github.com/jpe-ansible/ansible-splunk/commit/aa050840f4c9010367ba2dab753b01b0ae6f38f9))

## [0.130.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.129.0...v0.130.0) (2026-11-27)


### Features

* **validate:** flag invalid Splunk configuration keys with btool check ([#951](https://github.com/jpe-ansible/ansible-splunk/issues/951)) ([7b8ab60](https://github.com/jpe-ansible/ansible-splunk/commit/7b8ab60bc640efe2351d24011e1282eda97b2943))

## [0.129.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.128.2...v0.129.0) (2026-11-27)


### Features

* **search-head:** native install and licence manager playbook for a standalone search head ([#949](https://github.com/jpe-ansible/ansible-splunk/issues/949)) ([2ecde27](https://github.com/jpe-ansible/ansible-splunk/commit/2ecde272b0762fbcd89c19a1a5588b10a30cd4cc))

## [0.128.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.128.1...v0.128.2) (2026-11-27)


### Bug Fixes

* **sync-splunkbase:** make the release-history backfill opt-in ([#946](https://github.com/jpe-ansible/ansible-splunk/issues/946)) ([a1cfac9](https://github.com/jpe-ansible/ansible-splunk/commit/a1cfac9bafdd2c9deb9034b8b66404329a861c37))

## [0.128.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.128.0...v0.128.1) (2026-11-26)


### Bug Fixes

* **splunk_docker:** create the MCP token encryption key before minting ([#945](https://github.com/jpe-ansible/ansible-splunk/issues/945)) ([d146e87](https://github.com/jpe-ansible/ansible-splunk/commit/d146e878d6ac8177e074cf3e289c42d7d0b2ea74))

## [0.128.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.127.0...v0.128.0) (2026-11-26)


### Features

* **splunk_docker:** close Splunk's outbound paths when internet access is off ([#942](https://github.com/jpe-ansible/ansible-splunk/issues/942)) ([c6fa746](https://github.com/jpe-ansible/ansible-splunk/commit/c6fa74614efeaf900a14a90c6c7a4ed0efcd8e1d))

## [0.127.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.126.1...v0.127.0) (2026-11-26)


### Features

* **sync-splunkbase:** keep every Splunkbase and GitHub release under versioned keys ([#939](https://github.com/jpe-ansible/ansible-splunk/issues/939)) ([f3e6e41](https://github.com/jpe-ansible/ansible-splunk/commit/f3e6e4196972e41ee7de24e47736bf893efe12d1))

## [0.126.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.126.0...v0.126.1) (2026-11-25)


### Bug Fixes

* **splunk_docker:** project the licence pace alert from the last hour's rate ([#932](https://github.com/jpe-ansible/ansible-splunk/issues/932)) ([e2a7e96](https://github.com/jpe-ansible/ansible-splunk/commit/e2a7e9624dae4b870b8c6bb20ac691169a9eb6ce))

## [0.126.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.125.0...v0.126.0) (2026-11-25)


### Features

* **splunk_docker:** page when the daily licence usage nears its quota ([#930](https://github.com/jpe-ansible/ansible-splunk/issues/930)) ([f45e934](https://github.com/jpe-ansible/ansible-splunk/commit/f45e934a2aca759eba01f64add48bedf255e7510))

## [0.125.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.124.1...v0.125.0) (2026-11-23)


### Features

* **addons:** install the homelab dashboards app from its release ([#924](https://github.com/jpe-ansible/ansible-splunk/issues/924)) ([50b7063](https://github.com/jpe-ansible/ansible-splunk/commit/50b706383048d1f54497c95d1b852a1177d0042c))

## [0.124.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.124.0...v0.124.1) (2026-11-22)


### Bug Fixes

* **deps:** update dependency dryvist/splunk-homelab-alerts to v0.29.0 ([#922](https://github.com/jpe-ansible/ansible-splunk/issues/922)) ([7dc7593](https://github.com/jpe-ansible/ansible-splunk/commit/7dc7593788cc3cd2c6e0edf31286c5c7695097f1))

## [0.124.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.123.2...v0.124.0) (2026-11-22)


### Features

* **agents:** keep user-facing Splunk content out of this repository ([dda74eb](https://github.com/jpe-ansible/ansible-splunk/commit/dda74eb2c535ece02a086f62064ba600af246175))
* **agents:** keep user-facing Splunk content out of this repository ([#918](https://github.com/jpe-ansible/ansible-splunk/issues/918)) ([4ab945f](https://github.com/jpe-ansible/ansible-splunk/commit/4ab945f5e59b13b55bb0cf29a2398b8b13b4b565))

## [0.123.2](https://github.com/jpe-ansible/ansible-splunk/compare/v0.123.1...v0.123.2) (2026-11-22)


### Bug Fixes

* **deps:** update dependency dryvist/splunk-homelab-alerts to v0.28.0 ([#914](https://github.com/jpe-ansible/ansible-splunk/issues/914)) ([a82ff61](https://github.com/jpe-ansible/ansible-splunk/commit/a82ff6128cc2e8762bfbe0eebab08a257bc8059f))

## [0.123.1](https://github.com/jpe-ansible/ansible-splunk/compare/v0.123.0...v0.123.1) (2026-11-22)


### Bug Fixes

* **renovate:** release splunk-homelab-alerts pin updates ([#912](https://github.com/jpe-ansible/ansible-splunk/issues/912)) ([aaed36e](https://github.com/jpe-ansible/ansible-splunk/commit/aaed36e0b64e898923fa9c043a0c7576141c2549))

## [0.123.0](https://github.com/jpe-ansible/ansible-splunk/compare/v0.122.3...v0.123.0) (2026-11-20)


### Features

* **splunk:** retire the GPU utilization saved search ([#903](https://github.com/jpe-ansible/ansible-splunk/issues/903)) ([ef2db90](https://github.com/jpe-ansible/ansible-splunk/commit/ef2db903d56688f84fafb9c760b20ff60fe84607))

## [0.122.3](https://github.com/dryvist/ansible-splunk/compare/v0.122.2...v0.122.3) (2026-11-16)


### Bug Fixes

* **alerting:** deliver splunk-homelab-alerts detectors through the hub webhook ([#896](https://github.com/dryvist/ansible-splunk/issues/896)) ([8804451](https://github.com/dryvist/ansible-splunk/commit/8804451bcffb57855308204ae4689a8ddad2c689))

## [0.122.2](https://github.com/dryvist/ansible-splunk/compare/v0.122.1...v0.122.2) (2026-11-16)


### Bug Fixes

* **splunk_docker:** add slot duty to the LLM report and round the token maximum ([#891](https://github.com/dryvist/ansible-splunk/issues/891)) ([3b222fe](https://github.com/dryvist/ansible-splunk/commit/3b222fe2a17da880df2c606a66018b0e7ba51b6f))

## [0.122.1](https://github.com/dryvist/ansible-splunk/compare/v0.122.0...v0.122.1) (2026-11-16)


### Bug Fixes

* **splunk_docker:** report token utilization and prompt cache rate per LLM lane ([#888](https://github.com/dryvist/ansible-splunk/issues/888)) ([08dad26](https://github.com/dryvist/ansible-splunk/commit/08dad26580082525c2e7757dd29894fcd9832372))

## [0.122.0](https://github.com/dryvist/ansible-splunk/compare/v0.121.0...v0.122.0) (2026-11-16)


### Features

* **splunk_docker:** show a 12-hour sparkline and hourly change in the GPU report ([#885](https://github.com/dryvist/ansible-splunk/issues/885)) ([9ab9cf0](https://github.com/dryvist/ansible-splunk/commit/9ab9cf0bca85fee21e367ef66f71ff0caf7e0545))

## [0.121.0](https://github.com/dryvist/ansible-splunk/compare/v0.120.0...v0.121.0) (2026-11-15)


### Features

* **splunk_docker:** page only critical alerts and digest the rest every 12 hours ([#883](https://github.com/dryvist/ansible-splunk/issues/883)) ([d2fa8aa](https://github.com/dryvist/ansible-splunk/commit/d2fa8aad0c4c8fbd45fc0721cc1b61433fcd72df))

## [0.120.0](https://github.com/dryvist/ansible-splunk/compare/v0.119.7...v0.120.0) (2026-11-15)


### Features

* **splunk:** post GPU utilization to the status topic every 30 minutes ([#880](https://github.com/dryvist/ansible-splunk/issues/880)) ([c3ae1bb](https://github.com/dryvist/ansible-splunk/commit/c3ae1bb98a65fa6175e0422709d283ca85ac803f))

## [0.119.7](https://github.com/dryvist/ansible-splunk/compare/v0.119.6...v0.119.7) (2026-11-15)


### Bug Fixes

* **splunk_docker:** send one notification a day for backup gaps and unaccounted window use ([#876](https://github.com/dryvist/ansible-splunk/issues/876)) ([383dd54](https://github.com/dryvist/ansible-splunk/commit/383dd544cb96896d4f7a51fd0c23b51a934fb24a))

## [0.119.6](https://github.com/dryvist/ansible-splunk/compare/v0.119.5...v0.119.6) (2026-11-14)


### Bug Fixes

* **splunk_docker:** keep absent OpenBao source data a mapping ([#871](https://github.com/dryvist/ansible-splunk/issues/871)) ([24c8c79](https://github.com/dryvist/ansible-splunk/commit/24c8c79fb0a373afc1c69df2a9cbf3e0430592ac))

## [0.119.5](https://github.com/dryvist/ansible-splunk/compare/v0.119.4...v0.119.5) (2026-11-14)


### Bug Fixes

* **splunk_docker:** reconcile a role right after creating it ([#868](https://github.com/dryvist/ansible-splunk/issues/868)) ([e02f7f6](https://github.com/dryvist/ansible-splunk/commit/e02f7f63972de05704a6c8bcd1811543c7ece2ff))

## [0.119.4](https://github.com/dryvist/ansible-splunk/compare/v0.119.3...v0.119.4) (2026-11-14)


### Bug Fixes

* **splunk_docker:** skip every post-mint step in check mode ([#866](https://github.com/dryvist/ansible-splunk/issues/866)) ([45c4564](https://github.com/dryvist/ansible-splunk/commit/45c45642041d2cfd8ab0a6a60de7508da3cb979d))

## [0.119.3](https://github.com/dryvist/ansible-splunk/compare/v0.119.2...v0.119.3) (2026-11-14)


### Bug Fixes

* **splunk_docker:** skip the token mint block in check mode ([#863](https://github.com/dryvist/ansible-splunk/issues/863)) ([1494185](https://github.com/dryvist/ansible-splunk/commit/14941850146a858e5e20c8ea78ce89c1dfde8d0c))

## [0.119.2](https://github.com/dryvist/ansible-splunk/compare/v0.119.1...v0.119.2) (2026-11-14)


### Bug Fixes

* **splunk:** remove the sandbox-agent Splunk user and open-llm role ([#858](https://github.com/dryvist/ansible-splunk/issues/858)) ([ed51b86](https://github.com/dryvist/ansible-splunk/commit/ed51b86349fe04b4f2ef1d9a2a6737b19599d077))

## [0.119.1](https://github.com/dryvist/ansible-splunk/compare/v0.119.0...v0.119.1) (2026-11-14)


### Bug Fixes

* **splunk_docker:** repeat each high-priority alert at most once per 24 hours ([#857](https://github.com/dryvist/ansible-splunk/issues/857)) ([2ac9127](https://github.com/dryvist/ansible-splunk/commit/2ac91274f2ef3251082a6e7b6e1fd2629cef3b0a))

## [0.119.0](https://github.com/dryvist/ansible-splunk/compare/v0.118.1...v0.119.0) (2026-11-12)


### Features

* **alerts:** page on OpenBao admin-window RBAC writes ([#855](https://github.com/dryvist/ansible-splunk/issues/855)) ([da8728d](https://github.com/dryvist/ansible-splunk/commit/da8728d05a538251580632a128decea72e7bce21))

## [0.118.1](https://github.com/dryvist/ansible-splunk/compare/v0.118.0...v0.118.1) (2026-11-12)


### Bug Fixes

* **splunk_docker:** skip role verify in check mode for a role not yet created ([#853](https://github.com/dryvist/ansible-splunk/issues/853)) ([6b32769](https://github.com/dryvist/ansible-splunk/commit/6b3276930ad6aa5fb1477bcc04a00eabcb474d3e))

## [0.118.0](https://github.com/dryvist/ansible-splunk/compare/v0.117.0...v0.118.0) (2026-11-12)


### Features

* **validate:** show failure lines from earlier container starts ([#851](https://github.com/dryvist/ansible-splunk/issues/851)) ([68faf1d](https://github.com/dryvist/ansible-splunk/commit/68faf1d7dd3b71e23b052df9ca2761b82da57f03))

## [0.117.0](https://github.com/dryvist/ansible-splunk/compare/v0.116.0...v0.117.0) (2026-11-12)


### Features

* **validate:** print container state and a redacted log tail ([#848](https://github.com/dryvist/ansible-splunk/issues/848)) ([55fe0e3](https://github.com/dryvist/ansible-splunk/commit/55fe0e32fbd0b98c2682423d4b33ebda8286382d))

## [0.116.0](https://github.com/dryvist/ansible-splunk/compare/v0.115.0...v0.116.0) (2026-11-12)


### Features

* **splunk_docker:** add an opt-in tag that prunes unused Docker images ([#845](https://github.com/dryvist/ansible-splunk/issues/845)) ([e03e617](https://github.com/dryvist/ansible-splunk/commit/e03e6172aa09b55ceb0251f4eeb6f5e4bc6cdd59))

## [0.115.0](https://github.com/dryvist/ansible-splunk/compare/v0.114.4...v0.115.0) (2026-11-11)


### Features

* **splunk_docker:** reconcile a read-only platform search token ([#843](https://github.com/dryvist/ansible-splunk/issues/843)) ([9261a5e](https://github.com/dryvist/ansible-splunk/commit/9261a5e9e39ad3f2d267236f2393377283930547))

## [0.114.4](https://github.com/dryvist/ansible-splunk/compare/v0.114.3...v0.114.4) (2026-11-11)


### Bug Fixes

* **splunk:** key saved-search notifications per real key for 24 hours ([#840](https://github.com/dryvist/ansible-splunk/issues/840)) ([64a4424](https://github.com/dryvist/ansible-splunk/commit/64a4424dbf3f7a1af76afcb7f3948fc7e48f50df))

## [0.114.3](https://github.com/dryvist/ansible-splunk/compare/v0.114.2...v0.114.3) (2026-11-07)


### Bug Fixes

* **ci:** run the AI merge gate reviews on the review runner ([#831](https://github.com/dryvist/ansible-splunk/issues/831)) ([2e55067](https://github.com/dryvist/ansible-splunk/commit/2e5506723a34eef84c09895508e19b4f0447454c))

## [0.114.2](https://github.com/dryvist/ansible-splunk/compare/v0.114.1...v0.114.2) (2026-11-07)


### Bug Fixes

* **ci:** require agent platform conformance ([3c1fa89](https://github.com/dryvist/ansible-splunk/commit/3c1fa89aa7c962a9c85309e70a16fd61f132c8bc))

## [0.114.1](https://github.com/dryvist/ansible-splunk/compare/v0.114.0...v0.114.1) (2026-11-05)


### Bug Fixes

* **splunk:** check router silence over a 7-day lookback ([#822](https://github.com/dryvist/ansible-splunk/issues/822)) ([5d0ac31](https://github.com/dryvist/ansible-splunk/commit/5d0ac31b77cd5529eecb3b2c0a083da6b368da78))

## [0.114.0](https://github.com/dryvist/ansible-splunk/compare/v0.113.1...v0.114.0) (2026-11-05)


### Features

* **splunk:** aggregate host keys in alert digests ([#818](https://github.com/dryvist/ansible-splunk/issues/818)) ([6de4d12](https://github.com/dryvist/ansible-splunk/commit/6de4d1207e11c3449cab274901a0be299dc80504))

## [0.113.1](https://github.com/dryvist/ansible-splunk/compare/v0.113.0...v0.113.1) (2026-11-05)


### Bug Fixes

* **splunk:** suppress openbao snapshot silence alert for 24 hours ([#819](https://github.com/dryvist/ansible-splunk/issues/819)) ([cc8d52c](https://github.com/dryvist/ansible-splunk/commit/cc8d52c760ffbc5d8ca3bf7d5bab1c0a330886d1))

## [0.113.0](https://github.com/dryvist/ansible-splunk/compare/v0.112.2...v0.113.0) (2026-11-04)


### Features

* **splunk_docker:** alert on Proxmox guests without a backup in 48 hours ([#814](https://github.com/dryvist/ansible-splunk/issues/814)) ([f1fab3a](https://github.com/dryvist/ansible-splunk/commit/f1fab3a79f20e264d773d7da0916d201f5e3550b))

## [0.112.2](https://github.com/dryvist/ansible-splunk/compare/v0.112.1...v0.112.2) (2026-11-04)


### Bug Fixes

* **pre-commit:** wait for the ansible-lint lock without busy-polling ([#815](https://github.com/dryvist/ansible-splunk/issues/815)) ([3803421](https://github.com/dryvist/ansible-splunk/commit/3803421cc5ebea5ea67b330a607ab93eb11cc26b))

## [0.112.1](https://github.com/dryvist/ansible-splunk/compare/v0.112.0...v0.112.1) (2026-11-02)


### Bug Fixes

* **alerts:** lower WindowServer sustained CPU mean threshold to 100 ([#812](https://github.com/dryvist/ansible-splunk/issues/812)) ([159eb95](https://github.com/dryvist/ansible-splunk/commit/159eb95b3f70f860f955c3cd95e71245133a4be2))

## [0.112.0](https://github.com/dryvist/ansible-splunk/compare/v0.111.2...v0.112.0) (2026-11-02)


### Features

* **alerts:** add Mac runaway process and WindowServer CPU alerts ([#810](https://github.com/dryvist/ansible-splunk/issues/810)) ([dc41848](https://github.com/dryvist/ansible-splunk/commit/dc41848a679862afcf437dc1072b53704d6afa33))

## [0.111.2](https://github.com/dryvist/ansible-splunk/compare/v0.111.1...v0.111.2) (2026-11-02)


### Bug Fixes

* **alerts:** remove the redundant macos_edge_silence_detector ([#808](https://github.com/dryvist/ansible-splunk/issues/808)) ([37726a6](https://github.com/dryvist/ansible-splunk/commit/37726a6e2b8fd0e81aea99e69acd09e0a1101bff))

## [0.111.1](https://github.com/dryvist/ansible-splunk/compare/v0.111.0...v0.111.1) (2026-11-02)


### Bug Fixes

* **alerts:** exclude xpc-event spawns from the respawn-loop alert and add a lifecycle silence alert ([#806](https://github.com/dryvist/ansible-splunk/issues/806)) ([79e4219](https://github.com/dryvist/ansible-splunk/commit/79e42198cac27e207b6c5ce397b69b624c098dc9))

## [0.111.0](https://github.com/dryvist/ansible-splunk/compare/v0.110.0...v0.111.0) (2026-11-02)


### Features

* **alerts:** alert on Hermes Slack delivery drops ([#804](https://github.com/dryvist/ansible-splunk/issues/804)) ([95a9c01](https://github.com/dryvist/ansible-splunk/commit/95a9c019b3d030a6209ac925693c5180b0dcd678))

## [0.110.0](https://github.com/dryvist/ansible-splunk/compare/v0.109.0...v0.110.0) (2026-11-02)


### Features

* **splunk:** alert on Langfuse ingestion failure signatures ([#802](https://github.com/dryvist/ansible-splunk/issues/802)) ([65ede95](https://github.com/dryvist/ansible-splunk/commit/65ede95280d5004a59c3e0cf7de20cb14d83fbeb))

## [0.109.0](https://github.com/dryvist/ansible-splunk/compare/v0.108.0...v0.109.0) (2026-11-02)


### Features

* **splunk:** alert when pinned OpenBao policies need provisioning ([#800](https://github.com/dryvist/ansible-splunk/issues/800)) ([10c31e4](https://github.com/dryvist/ansible-splunk/commit/10c31e40817898247345fa5c763ef45d8da2d1bd))

## [0.108.0](https://github.com/dryvist/ansible-splunk/compare/v0.107.4...v0.108.0) (2026-11-01)


### Features

* **splunk:** mirror TA-Nvidia without installing it ([#798](https://github.com/dryvist/ansible-splunk/issues/798)) ([9237bdc](https://github.com/dryvist/ansible-splunk/commit/9237bdc9ad7a4b8b7354ccd0ff5d0764a9967278))

## [0.107.4](https://github.com/dryvist/ansible-splunk/compare/v0.107.3...v0.107.4) (2026-10-30)


### Bug Fixes

* **alerting:** follow shared Hindsight desired state ([8643a6f](https://github.com/dryvist/ansible-splunk/commit/8643a6f3003dc8f03088cad6781f0c56e01cebcd))
* **alerting:** follow shared Hindsight desired state ([#796](https://github.com/dryvist/ansible-splunk/issues/796)) ([7c08fbc](https://github.com/dryvist/ansible-splunk/commit/7c08fbc9b23db421c0347c7b747b6df94b86a771))
* **ci:** preserve the exact contract pin on cache hits ([81978f0](https://github.com/dryvist/ansible-splunk/commit/81978f0e61a2fcff298eb80fd3e75f5d2f14ec43))
* **deps:** pin the shared service-state contract ([f0ae76d](https://github.com/dryvist/ansible-splunk/commit/f0ae76dcfd1dcc3c16a5919c38539c8bc4372c5a))

## [0.107.3](https://github.com/dryvist/ansible-splunk/compare/v0.107.2...v0.107.3) (2026-10-30)


### Bug Fixes

* deploy splunk-homelab-alerts v0.24.0 ([#794](https://github.com/dryvist/ansible-splunk/issues/794)) ([cc720f6](https://github.com/dryvist/ansible-splunk/commit/cc720f63a3bd4ea7a14de8cecffceee1dfcfbea1))

## [0.107.2](https://github.com/dryvist/ansible-splunk/compare/v0.107.1...v0.107.2) (2026-10-29)


### Bug Fixes

* **ansible-runner:** export the converge identity to playbooks ([#791](https://github.com/dryvist/ansible-splunk/issues/791)) ([2b731b8](https://github.com/dryvist/ansible-splunk/commit/2b731b839c6463182dceb449934edb29795eb9fe))

## [0.107.1](https://github.com/dryvist/ansible-splunk/compare/v0.107.0...v0.107.1) (2026-10-28)


### Bug Fixes

* **splunk:** mint MCP tokens with POST to the tokens endpoint ([#788](https://github.com/dryvist/ansible-splunk/issues/788)) ([850dbcc](https://github.com/dryvist/ansible-splunk/commit/850dbcc89e0beec07123b3779f510de03932f6c7))

## [0.107.0](https://github.com/dryvist/ansible-splunk/compare/v0.106.0...v0.107.0) (2026-10-28)


### Features

* alert on WindowServer synchronize timeouts ([#786](https://github.com/dryvist/ansible-splunk/issues/786)) ([a6e0b47](https://github.com/dryvist/ansible-splunk/commit/a6e0b477e3c19abaa4cc1a813c3e462debc266f5))

## [0.106.0](https://github.com/dryvist/ansible-splunk/compare/v0.105.0...v0.106.0) (2026-10-28)


### Features

* alert on Mac stall monitor freeze samples ([#784](https://github.com/dryvist/ansible-splunk/issues/784)) ([bc600d5](https://github.com/dryvist/ansible-splunk/commit/bc600d5bef77c59b85fa73abd1aa0a434b907190))

## [0.105.0](https://github.com/dryvist/ansible-splunk/compare/v0.104.2...v0.105.0) (2026-10-28)


### Features

* alert on launchd service respawn loops ([#782](https://github.com/dryvist/ansible-splunk/issues/782)) ([c95ab21](https://github.com/dryvist/ansible-splunk/commit/c95ab21a36b270606f5f3fb033d39bc8f756adfc))

## [0.104.2](https://github.com/dryvist/ansible-splunk/compare/v0.104.1...v0.104.2) (2026-10-28)


### Bug Fixes

* deploy splunk-homelab-alerts v0.23.0 ([#780](https://github.com/dryvist/ansible-splunk/issues/780)) ([fec9f82](https://github.com/dryvist/ansible-splunk/commit/fec9f8296a584f0ddcf7980c5f4547830e83540c))

## [0.104.1](https://github.com/dryvist/ansible-splunk/compare/v0.104.0...v0.104.1) (2026-10-28)


### Bug Fixes

* **alerts:** match Hindsight retain failure lines from plugin v1.2.3 ([#778](https://github.com/dryvist/ansible-splunk/issues/778)) ([6b2af1f](https://github.com/dryvist/ansible-splunk/commit/6b2af1fff423afbef5968be028eee52b1681e30f))

## [0.104.0](https://github.com/dryvist/ansible-splunk/compare/v0.103.3...v0.104.0) (2026-10-28)


### Features

* **splunk_docker:** deploy splunk-homelab-alerts v0.22.0 ([#776](https://github.com/dryvist/ansible-splunk/issues/776)) ([9b8538f](https://github.com/dryvist/ansible-splunk/commit/9b8538f50530997de2e775d7adc54469593360af))

## [0.103.3](https://github.com/dryvist/ansible-splunk/compare/v0.103.2...v0.103.3) (2026-10-26)


### Bug Fixes

* deploy splunk-homelab-alerts v0.20.1 ([#774](https://github.com/dryvist/ansible-splunk/issues/774)) ([675ed17](https://github.com/dryvist/ansible-splunk/commit/675ed17bf9a182cc89b5066832bfb692f5842b8c))

## [0.103.2](https://github.com/dryvist/ansible-splunk/compare/v0.103.1...v0.103.2) (2026-10-25)


### Bug Fixes

* deploy splunk-homelab-alerts v0.19.0 ([#772](https://github.com/dryvist/ansible-splunk/issues/772)) ([354bee5](https://github.com/dryvist/ansible-splunk/commit/354bee5be17746b1ed07ac60085c806f673158fc))

## [0.103.1](https://github.com/dryvist/ansible-splunk/compare/v0.103.0...v0.103.1) (2026-10-24)


### Bug Fixes

* search the agent session indexes by default ([#770](https://github.com/dryvist/ansible-splunk/issues/770)) ([a2e4953](https://github.com/dryvist/ansible-splunk/commit/a2e4953b0447dda05371ba291bef578b968f38f8))

## [0.103.0](https://github.com/dryvist/ansible-splunk/compare/v0.102.2...v0.103.0) (2026-10-24)


### Features

* manage the agent-session indexer search user ([#768](https://github.com/dryvist/ansible-splunk/issues/768)) ([41144d8](https://github.com/dryvist/ansible-splunk/commit/41144d8b9cc1aa90c69a93f160895d3420d60028))

## [0.102.2](https://github.com/dryvist/ansible-splunk/compare/v0.102.1...v0.102.2) (2026-10-24)


### Bug Fixes

* declare the agent-session indexer token owner ([#766](https://github.com/dryvist/ansible-splunk/issues/766)) ([78e59a8](https://github.com/dryvist/ansible-splunk/commit/78e59a8bf360a547083daf376878739cf359672a))

## [0.102.1](https://github.com/dryvist/ansible-splunk/compare/v0.102.0...v0.102.1) (2026-10-24)


### Bug Fixes

* deploy splunk-homelab-alerts v0.18.0 ([#764](https://github.com/dryvist/ansible-splunk/issues/764)) ([98d61ba](https://github.com/dryvist/ansible-splunk/commit/98d61ba2f7f0f00189ca609a7cf5f024c7323105))

## [0.102.0](https://github.com/dryvist/ansible-splunk/compare/v0.101.0...v0.102.0) (2026-10-23)


### Features

* **alerts:** page on UniFi IPS threat blocks ([#758](https://github.com/dryvist/ansible-splunk/issues/758)) ([868a738](https://github.com/dryvist/ansible-splunk/commit/868a7388570044711cdcd72c211ca78a7b664685))

## [0.101.0](https://github.com/dryvist/ansible-splunk/compare/v0.100.0...v0.101.0) (2026-10-22)


### Features

* alert on low-host converge runs ([#755](https://github.com/dryvist/ansible-splunk/issues/755)) ([ff6c879](https://github.com/dryvist/ansible-splunk/commit/ff6c879162f445320dfddf52b6872a071d36e12f))
* **alerts:** detect state API 5xx responses ([#752](https://github.com/dryvist/ansible-splunk/issues/752)) ([f9f08db](https://github.com/dryvist/ansible-splunk/commit/f9f08db9cc13f894adf76e4a1ef8cc981e34ccb4))

## [0.100.0](https://github.com/dryvist/ansible-splunk/compare/v0.99.13...v0.100.0) (2026-10-21)


### Features

* alert on Proxmox HA fencing and quorum loss ([#749](https://github.com/dryvist/ansible-splunk/issues/749)) ([313b2c1](https://github.com/dryvist/ansible-splunk/commit/313b2c1686f725bba967a492e42c02c32d331f3a))
* **alerts:** detect consecutive Hindsight retain failures ([#754](https://github.com/dryvist/ansible-splunk/issues/754)) ([92c5338](https://github.com/dryvist/ansible-splunk/commit/92c5338f57aef5d305e2cc656093e74b3807f3dc))
* **alerts:** detect low LiteLLM request volume ([#753](https://github.com/dryvist/ansible-splunk/issues/753)) ([011794e](https://github.com/dryvist/ansible-splunk/commit/011794e6afd2bcee59e99548580d0c432bb6e41d))
* summarize fleet syslog silence ([#750](https://github.com/dryvist/ansible-splunk/issues/750)) ([1b6875b](https://github.com/dryvist/ansible-splunk/commit/1b6875bc9afe0d82d96dbe7c329e0e299826e6db))


### Bug Fixes

* bound index gap detector lookback ([#751](https://github.com/dryvist/ansible-splunk/issues/751)) ([db36051](https://github.com/dryvist/ansible-splunk/commit/db36051a598dc5f5b0f555b982d906ba47341846))

## [0.99.13](https://github.com/dryvist/ansible-splunk/compare/v0.99.12...v0.99.13) (2026-10-20)


### Bug Fixes

* **splunk_docker:** adapt LLM pipeline silence threshold ([#747](https://github.com/dryvist/ansible-splunk/issues/747)) ([8c96031](https://github.com/dryvist/ansible-splunk/commit/8c960318bbe3ef425d564869c74980688a156677))

## [0.99.12](https://github.com/dryvist/ansible-splunk/compare/v0.99.11...v0.99.12) (2026-10-20)


### Bug Fixes

* **splunk_docker:** read leader-only OpenBao metrics from the active node ([#745](https://github.com/dryvist/ansible-splunk/issues/745)) ([7af649e](https://github.com/dryvist/ansible-splunk/commit/7af649ec5516bcbaf430238de54675118fd358a1))

## [0.99.11](https://github.com/dryvist/ansible-splunk/compare/v0.99.10...v0.99.11) (2026-10-20)


### Bug Fixes

* make OS silence roster-driven ([#743](https://github.com/dryvist/ansible-splunk/issues/743)) ([36a7794](https://github.com/dryvist/ansible-splunk/commit/36a77945e1421d604bd0810edf007372a7980c44))

## [0.99.10](https://github.com/dryvist/ansible-splunk/compare/v0.99.9...v0.99.10) (2026-10-20)


### Performance

* **molecule:** use overlay2 and a registry mirror for nested Docker ([#740](https://github.com/dryvist/ansible-splunk/issues/740)) ([7573505](https://github.com/dryvist/ansible-splunk/commit/75735052d1a705bfb33b48eda9a7f3d1946877fa))

## [0.99.9](https://github.com/dryvist/ansible-splunk/compare/v0.99.8...v0.99.9) (2026-10-20)


### Bug Fixes

* **splunk_docker:** use REST action list for overrides ([#739](https://github.com/dryvist/ansible-splunk/issues/739)) ([7a2e534](https://github.com/dryvist/ansible-splunk/commit/7a2e534b6f0bb86032641cf316bbb9cd6c4e68af))

## [0.99.8](https://github.com/dryvist/ansible-splunk/compare/v0.99.7...v0.99.8) (2026-10-20)


### Bug Fixes

* **splunk_docker:** name the saved-search settings that differ ([#737](https://github.com/dryvist/ansible-splunk/issues/737)) ([6f68d5c](https://github.com/dryvist/ansible-splunk/commit/6f68d5c34cfd3ac28b2708450e67a97437bccb5e))

## [0.99.7](https://github.com/dryvist/ansible-splunk/compare/v0.99.6...v0.99.7) (2026-10-20)


### Bug Fixes

* **splunk_docker:** manage runtime configuration in app scope ([#731](https://github.com/dryvist/ansible-splunk/issues/731)) ([dfd7315](https://github.com/dryvist/ansible-splunk/commit/dfd73158d7f5899b0cb47e771a0d8032d1300158))

## [0.99.6](https://github.com/dryvist/ansible-splunk/compare/v0.99.5...v0.99.6) (2026-10-20)


### Bug Fixes

* **splunkbase:** skip unchanged tag and manifest writes ([#733](https://github.com/dryvist/ansible-splunk/issues/733)) ([35d06a6](https://github.com/dryvist/ansible-splunk/commit/35d06a6de3b9345612d9db27d3b942dc51a83ee5))

## [0.99.5](https://github.com/dryvist/ansible-splunk/compare/v0.99.4...v0.99.5) (2026-10-20)


### Bug Fixes

* **splunk_docker:** normalize saved-search boolean values ([#732](https://github.com/dryvist/ansible-splunk/issues/732)) ([380e075](https://github.com/dryvist/ansible-splunk/commit/380e0751d1a3340b3a7bdeb74d017c79d4b96e55))

## [0.99.4](https://github.com/dryvist/ansible-splunk/compare/v0.99.3...v0.99.4) (2026-10-20)


### Bug Fixes

* **splunkbase:** keep empty resolution plans as no-ops ([#728](https://github.com/dryvist/ansible-splunk/issues/728)) ([2bbb42d](https://github.com/dryvist/ansible-splunk/commit/2bbb42dce073b0b7be69713ab36212653e45c0af))

## [0.99.3](https://github.com/dryvist/ansible-splunk/compare/v0.99.2...v0.99.3) (2026-10-20)


### Bug Fixes

* **splunkbase:** preview sync decisions in check mode ([#727](https://github.com/dryvist/ansible-splunk/issues/727)) ([59e3653](https://github.com/dryvist/ansible-splunk/commit/59e3653d156a7cb90d6fa143c17cae208fcf9b3d))

## [0.99.2](https://github.com/dryvist/ansible-splunk/compare/v0.99.1...v0.99.2) (2026-10-20)


### Bug Fixes

* apply HEC input changes before live verification ([#724](https://github.com/dryvist/ansible-splunk/issues/724)) ([33acbc6](https://github.com/dryvist/ansible-splunk/commit/33acbc608a7ec815124e77e518f9e8bcd2d67038))
* compare volume caps against usable filesystem capacity ([#722](https://github.com/dryvist/ansible-splunk/issues/722)) ([de45912](https://github.com/dryvist/ansible-splunk/commit/de45912c6dbcd9f3a9fbc91d278a878c6a6f46fd))
* run object-storage tag probes in check mode ([#723](https://github.com/dryvist/ansible-splunk/issues/723)) ([098df1e](https://github.com/dryvist/ansible-splunk/commit/098df1e28b085c8fed9d6a8c2040705ada27185e))

## [0.99.1](https://github.com/dryvist/ansible-splunk/compare/v0.99.0...v0.99.1) (2026-10-20)


### Bug Fixes

* **deps:** require amazon.aws 11.3.0 or newer ([#720](https://github.com/dryvist/ansible-splunk/issues/720)) ([15b8ef9](https://github.com/dryvist/ansible-splunk/commit/15b8ef9935f2849c33f802b206d8c1948246f2c4))

## [0.99.0](https://github.com/dryvist/ansible-splunk/compare/v0.98.0...v0.99.0) (2026-10-17)


### Features

* **indexes:** add github_actions index ([#712](https://github.com/dryvist/ansible-splunk/issues/712)) ([f5e5749](https://github.com/dryvist/ansible-splunk/commit/f5e5749a55787a0204259783381d3ddcd4bacb88))

## [0.98.0](https://github.com/dryvist/ansible-splunk/compare/v0.97.2...v0.98.0) (2026-10-14)


### Features

* **alerts:** add Proxmox node boot alert ([#708](https://github.com/dryvist/ansible-splunk/issues/708)) ([900fd83](https://github.com/dryvist/ansible-splunk/commit/900fd833034af30ecd8b44afb3566aef5de583f0))


### Bug Fixes

* **splunk_docker:** pin splunk-homelab-alerts v0.11.0 ([#707](https://github.com/dryvist/ansible-splunk/issues/707)) ([8ec461c](https://github.com/dryvist/ansible-splunk/commit/8ec461c38e7bad2a6205e8796b25594ab241d3db))

## [0.97.2](https://github.com/dryvist/ansible-splunk/compare/v0.97.1...v0.97.2) (2026-10-14)


### Bug Fixes

* **splunk_docker:** install pinned GitHub-release add-ons by tag ([#705](https://github.com/dryvist/ansible-splunk/issues/705)) ([b69f11a](https://github.com/dryvist/ansible-splunk/commit/b69f11aa188bc8677013a9809881ad61c36c82ef))

## [0.97.1](https://github.com/dryvist/ansible-splunk/compare/v0.97.0...v0.97.1) (2026-10-13)


### Bug Fixes

* **splunk_docker:** lower the cold volume cap below available space ([#702](https://github.com/dryvist/ansible-splunk/issues/702)) ([d3c6ee6](https://github.com/dryvist/ansible-splunk/commit/d3c6ee6835bf9470fc6a9e76883e4b1dfb2a5135))
* **splunk:** run read-only probes in check mode ([#703](https://github.com/dryvist/ansible-splunk/issues/703)) ([ff136db](https://github.com/dryvist/ansible-splunk/commit/ff136db34bea08ace3c4b8b538f30c63f6df76cb))

## [0.97.0](https://github.com/dryvist/ansible-splunk/compare/v0.96.0...v0.97.0) (2026-10-13)


### Features

* **splunk:** add bounded open-llm search identity ([261d2c2](https://github.com/dryvist/ansible-splunk/commit/261d2c262f0a301a25217f8592eb988ff5fb1bf0))
* **splunk:** add open-llm search role and sandbox-agent user ([#698](https://github.com/dryvist/ansible-splunk/issues/698)) ([c9c6ff8](https://github.com/dryvist/ansible-splunk/commit/c9c6ff8912cf8c371c466facae0adf76d7889e51))


### Bug Fixes

* **splunk:** default token field outside user loop ([32e9f58](https://github.com/dryvist/ansible-splunk/commit/32e9f5876dc29c8084c81403309b088a5619b85f))

## [0.96.0](https://github.com/dryvist/ansible-splunk/compare/v0.95.1...v0.96.0) (2026-10-13)


### Features

* **splunk_docker:** declare the llm_pricefeed index ([0843500](https://github.com/dryvist/ansible-splunk/commit/08435009898ae74fbc80a7c913686ca09edf6cea))
* **splunk_docker:** declare the llm_pricefeed index ([#696](https://github.com/dryvist/ansible-splunk/issues/696)) ([dfe86ab](https://github.com/dryvist/ansible-splunk/commit/dfe86ab0e8a84559da8b86f8c45d0f6fb89fa441))
* **splunk_docker:** give the price feed a daily silence threshold ([c9ece6a](https://github.com/dryvist/ansible-splunk/commit/c9ece6a7257a2f4a3a2f5b8fac8734c785966a8c))

## [0.95.1](https://github.com/dryvist/ansible-splunk/compare/v0.95.0...v0.95.1) (2026-10-12)


### Bug Fixes

* **alerting:** clarify OpenBao reason labels ([cd70473](https://github.com/dryvist/ansible-splunk/commit/cd704735462f8d44628d5d3cfad237f46b568d3e))
* **alerting:** clarify OpenBao reason labels ([#692](https://github.com/dryvist/ansible-splunk/issues/692)) ([487c01c](https://github.com/dryvist/ansible-splunk/commit/487c01c95648d68f04ca23393e217f4160645643))

## [0.95.0](https://github.com/dryvist/ansible-splunk/compare/v0.94.0...v0.95.0) (2026-10-12)


### Features

* **addons:** mirror sample Splunkbase packages without installing them ([#690](https://github.com/dryvist/ansible-splunk/issues/690)) ([a14686d](https://github.com/dryvist/ansible-splunk/commit/a14686d0e35243dfaa62243f259c9df87fb68f19))

## [0.94.0](https://github.com/dryvist/ansible-splunk/compare/v0.93.1...v0.94.0) (2026-10-12)


### Features

* **splunk_docker:** add pool-fill, swap and ClickHouse disk alerts ([#687](https://github.com/dryvist/ansible-splunk/issues/687)) ([4813f71](https://github.com/dryvist/ansible-splunk/commit/4813f71ffe9af56cc497386beb289943789c381e))


### Bug Fixes

* **splunk_docker:** fetch the AI Observability add-ons from their current owner ([b8d1aec](https://github.com/dryvist/ansible-splunk/commit/b8d1aec9ca34f477455edbc46370f7f6d058aaad))
* **splunk_docker:** update add-on download owners ([#689](https://github.com/dryvist/ansible-splunk/issues/689)) ([b8d1aec](https://github.com/dryvist/ansible-splunk/commit/b8d1aec9ca34f477455edbc46370f7f6d058aaad))

## [0.93.1](https://github.com/dryvist/ansible-splunk/compare/v0.93.0...v0.93.1) (2026-10-11)


### Bug Fixes

* **openbao:** skip held summary values in the request latency alert ([#685](https://github.com/dryvist/ansible-splunk/issues/685)) ([0ee6d77](https://github.com/dryvist/ansible-splunk/commit/0ee6d776065cd644191f530ed1cd019eb664e113))

## [0.93.0](https://github.com/dryvist/ansible-splunk/compare/v0.92.2...v0.93.0) (2026-10-11)


### Features

* **openbao:** alert on admin-window use no Claude Code session accounts for ([27449da](https://github.com/dryvist/ansible-splunk/commit/27449da5ba5f8b4ad7077aaaab4e505c8ef60111))
* **openbao:** alert on admin-window use no Claude Code session accounts for ([#679](https://github.com/dryvist/ansible-splunk/issues/679)) ([f7a95ac](https://github.com/dryvist/ansible-splunk/commit/f7a95ac5e753410dde1aac984a5bcf0c3fb11053))
* **splunk_docker:** add Proxmox HA fence and recovery-error alerts ([#683](https://github.com/dryvist/ansible-splunk/issues/683)) ([26baf7c](https://github.com/dryvist/ansible-splunk/commit/26baf7c54b39ecdd3f374464ce0d4fdce160c9ba))

## [0.92.2](https://github.com/dryvist/ansible-splunk/compare/v0.92.1...v0.92.2) (2026-10-10)


### Bug Fixes

* **pre-commit:** report when the ansible-lint lock tools are missing ([#660](https://github.com/dryvist/ansible-splunk/issues/660)) ([5e094f8](https://github.com/dryvist/ansible-splunk/commit/5e094f81d7ad199b2c1c5c5fc53136b2a779707c))

## [0.92.1](https://github.com/dryvist/ansible-splunk/compare/v0.92.0...v0.92.1) (2026-10-10)


### Performance

* **pre-commit:** lint only staged files with ansible-lint ([#654](https://github.com/dryvist/ansible-splunk/issues/654)) ([99df257](https://github.com/dryvist/ansible-splunk/commit/99df2576a962fbac1b2f54fd1b6b157662a2166b))

## [0.92.0](https://github.com/dryvist/ansible-splunk/compare/v0.91.0...v0.92.0) (2026-10-10)


### Features

* **openbao:** alert on request, raft commit, follower and guest IO latency ([#656](https://github.com/dryvist/ansible-splunk/issues/656)) ([22e8e68](https://github.com/dryvist/ansible-splunk/commit/22e8e68757e4523afb608afdb50ee3433928c9ce))

## [0.91.0](https://github.com/dryvist/ansible-splunk/compare/v0.90.1...v0.91.0) (2026-10-10)


### Features

* **splunk_docker:** longest-prefix volume resolution and 30-day firewall/os retention ([#653](https://github.com/dryvist/ansible-splunk/issues/653)) ([6d8c89c](https://github.com/dryvist/ansible-splunk/commit/6d8c89c7146f678c30d4c8a195465f316055d0a9))

## [0.90.1](https://github.com/dryvist/ansible-splunk/compare/v0.90.0...v0.90.1) (2026-10-09)


### Bug Fixes

* **openbao:** page raft quorum below the declared voter count ([#651](https://github.com/dryvist/ansible-splunk/issues/651)) ([2c7506d](https://github.com/dryvist/ansible-splunk/commit/2c7506d8bcdbb73d5ec6ea5ef524718e00544189))

## [0.90.0](https://github.com/dryvist/ansible-splunk/compare/v0.89.3...v0.90.0) (2026-10-09)


### Features

* **splunk_docker:** cap archive uploads with an rclone bandwidth timetable ([93ac919](https://github.com/dryvist/ansible-splunk/commit/93ac9199bba48128bc358e28b5b2856229008c8f))
* **splunk_docker:** scheduled aggregate bandwidth cap for archive uploads ([64525c0](https://github.com/dryvist/ansible-splunk/commit/64525c035d33b94af4aadf655a864ea28dc80b7e))

## [0.89.3](https://github.com/dryvist/ansible-splunk/compare/v0.89.2...v0.89.3) (2026-10-09)


### Bug Fixes

* **openbao:** suppress privileged-use alerts per request id ([396ab24](https://github.com/dryvist/ansible-splunk/commit/396ab24bdad498aafd8148e61b8890cd747fc8df))
* **openbao:** window privileged-use alert on index time ([febef8f](https://github.com/dryvist/ansible-splunk/commit/febef8fc8c88d10295d37e8ffff8e9d2c234f0da))
* **openbao:** window privileged-use alert on index time ([714ce72](https://github.com/dryvist/ansible-splunk/commit/714ce72cd78139defbb1d01ccc9187754878a7b7))

## [0.89.2](https://github.com/dryvist/ansible-splunk/compare/v0.89.1...v0.89.2) (2026-10-08)


### Bug Fixes

* **ci:** grant actions: read to daily run limit reusables ([#643](https://github.com/dryvist/ansible-splunk/issues/643)) ([7bfdf03](https://github.com/dryvist/ansible-splunk/commit/7bfdf03da9c6a91015d4bcda07d00f3ce2810f71))

## [0.89.1](https://github.com/dryvist/ansible-splunk/compare/v0.89.0...v0.89.1) (2026-10-08)


### Bug Fixes

* **splunk:** route informational alerts to the status topic ([#638](https://github.com/dryvist/ansible-splunk/issues/638)) ([ff9a2b5](https://github.com/dryvist/ansible-splunk/commit/ff9a2b57e47d81781f1b362b43fced2b67d03aff))

## [0.89.0](https://github.com/dryvist/ansible-splunk/compare/v0.88.0...v0.89.0) (2026-10-05)


### Features

* **splunk:** add daily LLM token usage search ([807355a](https://github.com/dryvist/ansible-splunk/commit/807355a02306e182463c787582d57006332481f6))
* **splunk:** add daily LLM token usage search ([85523ff](https://github.com/dryvist/ansible-splunk/commit/85523ffa867acd60649653a3e9a7313a320afcab))
* **splunk:** install packaged token usage report ([4878987](https://github.com/dryvist/ansible-splunk/commit/487898727247646bdf0033080ad5c96901d02cbe))


### Bug Fixes

* **splunk:** group token usage by daily span ([ad450e3](https://github.com/dryvist/ansible-splunk/commit/ad450e36e84c350e4801ee09e74f6caa99decf15))

## [0.88.0](https://github.com/dryvist/ansible-splunk/compare/v0.87.0...v0.88.0) (2026-10-04)


### Features

* **indexes:** add the openrouter index ([a9a2cac](https://github.com/dryvist/ansible-splunk/commit/a9a2cac7f6a97ba1e0e10b5a15e80432186d700f))
* **indexes:** add the openrouter index ([6f8b62a](https://github.com/dryvist/ansible-splunk/commit/6f8b62ad95f85eadd09c8fa9863d2a861b954008))


### Bug Fixes

* **savedsearches:** page each silent host once per suppress period ([afdae3b](https://github.com/dryvist/ansible-splunk/commit/afdae3b7e199535294d187b88ca0fe955bf464d5))
* **savedsearches:** page each silent host once per suppress period ([46fcb68](https://github.com/dryvist/ansible-splunk/commit/46fcb68c424bcc68642aab1c1f59134c52c3a23f))

## [0.87.0](https://github.com/dryvist/ansible-splunk/compare/v0.86.1...v0.87.0) (2026-10-03)


### Features

* **splunk_docker:** deliver alerts only through the ntfy hub ([d76a7ea](https://github.com/dryvist/ansible-splunk/commit/d76a7eafcdca7a52859538abe7842b8bb47ab256))

## [0.86.1](https://github.com/dryvist/ansible-splunk/compare/v0.86.0...v0.86.1) (2026-10-03)


### Bug Fixes

* **alerting:** silence and hardware alerts suppress on the matched set ([#622](https://github.com/dryvist/ansible-splunk/issues/622)) ([b3e9d18](https://github.com/dryvist/ansible-splunk/commit/b3e9d180663f8e2828c5f0fcf1fda32b4d3388e5))

## [0.86.0](https://github.com/dryvist/ansible-splunk/compare/v0.85.1...v0.86.0) (2026-10-03)


### Features

* **alerting:** gateway WAN transition and down-state alerts ([#619](https://github.com/dryvist/ansible-splunk/issues/619)) ([8dbcb66](https://github.com/dryvist/ansible-splunk/commit/8dbcb662639a4fef79d463dffc300ca20595a071))

## [0.85.1](https://github.com/dryvist/ansible-splunk/compare/v0.85.0...v0.85.1) (2026-10-03)


### Bug Fixes

* **alerting:** per-host silence baseline from p95 bin gaps ([#617](https://github.com/dryvist/ansible-splunk/issues/617)) ([082c0d5](https://github.com/dryvist/ansible-splunk/commit/082c0d5189a7807e8e7369e7cbbec25d2e9418b2))

## [0.85.0](https://github.com/dryvist/ansible-splunk/compare/v0.84.1...v0.85.0) (2026-10-03)


### Features

* **savedsearches:** alert on Mac LLM HAProxy queue saturation or 5xx ([#615](https://github.com/dryvist/ansible-splunk/issues/615)) ([7cc8877](https://github.com/dryvist/ansible-splunk/commit/7cc887708b7efaec2e39da138f636d859a15d7b9))

## [0.84.1](https://github.com/dryvist/ansible-splunk/compare/v0.84.0...v0.84.1) (2026-10-02)


### Bug Fixes

* **splunk_docker:** per-stanza hub delivery with readable ntfy messages ([#613](https://github.com/dryvist/ansible-splunk/issues/613)) ([bda593e](https://github.com/dryvist/ansible-splunk/commit/bda593ec1cf251d544e29985a2871b1135e4558f))

## [0.84.0](https://github.com/dryvist/ansible-splunk/compare/v0.83.0...v0.84.0) (2026-10-01)


### Features

* **alerting:** page on Hindsight bank-DR export/drill failure and silence ([#607](https://github.com/dryvist/ansible-splunk/issues/607)) ([36c58a3](https://github.com/dryvist/ansible-splunk/commit/36c58a31024393e736220dbbf30b53092a8103ba))

## [0.83.0](https://github.com/dryvist/ansible-splunk/compare/v0.82.1...v0.83.0) (2026-09-28)


### Features

* **splunk:** let hermes_search read licenser, license warnings and health ([#608](https://github.com/dryvist/ansible-splunk/issues/608)) ([adddde3](https://github.com/dryvist/ansible-splunk/commit/adddde34efcba43f8c29f97ec0ffed6f4e530055))

## [0.82.1](https://github.com/dryvist/ansible-splunk/compare/v0.82.0...v0.82.1) (2026-09-26)


### Bug Fixes

* **silence-exemptions:** remove stale hindsight never-ingested exemption ([085201e](https://github.com/dryvist/ansible-splunk/commit/085201e877bc8ee26c75f94d610f0cf94e57c78b))

## [0.82.0](https://github.com/dryvist/ansible-splunk/compare/v0.81.3...v0.82.0) (2026-09-26)


### Features

* **savedsearches:** alert on unhealthy workstation off-box copy jobs ([#604](https://github.com/dryvist/ansible-splunk/issues/604)) ([cb297b3](https://github.com/dryvist/ansible-splunk/commit/cb297b385d7b72065d1415e1409a9968a78b6395))

## [0.81.3](https://github.com/dryvist/ansible-splunk/compare/v0.81.2...v0.81.3) (2026-09-25)


### Bug Fixes

* **splunk:** add the cribl_internal index ([#601](https://github.com/dryvist/ansible-splunk/issues/601)) ([48eccbd](https://github.com/dryvist/ansible-splunk/commit/48eccbd0496fc3e153f8d65318fb52b10cc3e932))

## [0.81.2](https://github.com/dryvist/ansible-splunk/compare/v0.81.1...v0.81.2) (2026-09-25)


### Bug Fixes

* **splunk:** add the docling index ([#599](https://github.com/dryvist/ansible-splunk/issues/599)) ([924933d](https://github.com/dryvist/ansible-splunk/commit/924933d81353ea11cec24be1be43cc67612a74b6))

## [0.81.1](https://github.com/dryvist/ansible-splunk/compare/v0.81.0...v0.81.1) (2026-09-25)


### Bug Fixes

* **molecule:** raise the Docker API timeout for instance create and destroy ([#597](https://github.com/dryvist/ansible-splunk/issues/597)) ([96b7efd](https://github.com/dryvist/ansible-splunk/commit/96b7efd1a13ddcce26190a62db0cd7c954a530a9))

## [0.81.0](https://github.com/dryvist/ansible-splunk/compare/v0.80.0...v0.81.0) (2026-09-23)


### Features

* **alerts:** alert on every github-admin-claude OpenBao login ([#594](https://github.com/dryvist/ansible-splunk/issues/594)) ([927330b](https://github.com/dryvist/ansible-splunk/commit/927330b25a0a1a7f7da1096763073e559a5c4a1b))

## [0.80.0](https://github.com/dryvist/ansible-splunk/compare/v0.79.0...v0.80.0) (2026-09-23)


### Features

* **splunk_docker:** add PVE ZFS I/O-stall detector ([#592](https://github.com/dryvist/ansible-splunk/issues/592)) ([e6104cc](https://github.com/dryvist/ansible-splunk/commit/e6104cc45eec9e1316f4421226acb1045998e37a))

## [0.79.0](https://github.com/dryvist/ansible-splunk/compare/v0.78.0...v0.79.0) (2026-09-22)


### Features

* **splunk:** add openbao ingress backend-burst alert ([#589](https://github.com/dryvist/ansible-splunk/issues/589)) ([5a0e4cc](https://github.com/dryvist/ansible-splunk/commit/5a0e4ccfd456cc10f4d43fa2f0e179fe67a8e65d))

## [0.78.0](https://github.com/dryvist/ansible-splunk/compare/v0.77.2...v0.78.0) (2026-09-22)


### Features

* **splunk:** add a Terrakube job-error detector ([#588](https://github.com/dryvist/ansible-splunk/issues/588)) ([e1e1424](https://github.com/dryvist/ansible-splunk/commit/e1e14248ed13b8fe2b0427c7c8055cad86f2c677))

## [0.77.2](https://github.com/dryvist/ansible-splunk/compare/v0.77.1...v0.77.2) (2026-09-19)


### Bug Fixes

* **ci:** cache Galaxy collections in the data-contract workflow ([b4904ed](https://github.com/dryvist/ansible-splunk/commit/b4904ed951ceacf6ea422fcd7f03c3a466806b87))
* **ci:** cache Galaxy collections in the data-contract workflow ([0212629](https://github.com/dryvist/ansible-splunk/commit/0212629536dab2256d144fd0b00149105dba04a0))

## [0.77.1](https://github.com/dryvist/ansible-splunk/compare/v0.77.0...v0.77.1) (2026-09-19)


### Bug Fixes

* **ci:** forward the router secrets to ai-pr-care with secrets: inherit ([37de88c](https://github.com/dryvist/ansible-splunk/commit/37de88c7be12fd3c2db899f562e5ddcb30dbf110))
* **ci:** forward the router secrets to ai-pr-care with secrets: inherit ([a8e5a9c](https://github.com/dryvist/ansible-splunk/commit/a8e5a9cdab4cca569f75e1d87d1c1247ea9fa0f8))

## [0.77.0](https://github.com/dryvist/ansible-splunk/compare/v0.76.0...v0.77.0) (2026-09-13)


### Features

* exempt structurally-empty indexes from index_gap_detector ([#576](https://github.com/dryvist/ansible-splunk/issues/576)) ([686b460](https://github.com/dryvist/ansible-splunk/commit/686b4609db717e049bacb3e7cfed98f7c8e6a09a))

## [0.76.0](https://github.com/dryvist/ansible-splunk/compare/v0.75.1...v0.76.0) (2026-09-13)


### Features

* **splunk_docker:** add MCP-token rotator identity, drop expiry to 47d ([#577](https://github.com/dryvist/ansible-splunk/issues/577)) ([c4e12f1](https://github.com/dryvist/ansible-splunk/commit/c4e12f107770fa28da93b85ef38082a6ffbd3c04))

## [0.75.1](https://github.com/dryvist/ansible-splunk/compare/v0.75.0...v0.75.1) (2026-09-12)


### Bug Fixes

* separate adjacent conf includes and correct a test-harness default ([#574](https://github.com/dryvist/ansible-splunk/issues/574)) ([29e2558](https://github.com/dryvist/ansible-splunk/commit/29e25584a08b547c65a3f66057b476fefcf20e3b))

## [0.75.0](https://github.com/dryvist/ansible-splunk/compare/v0.74.1...v0.75.0) (2026-09-12)


### Features

* **splunk_docker:** add hermes_failure_classes saved search ([#568](https://github.com/dryvist/ansible-splunk/issues/568)) ([ed73f2c](https://github.com/dryvist/ansible-splunk/commit/ed73f2c43be7e6136e2eeb69fe3e974da3e4dc2e))
* **splunk_docker:** add llm-serving 429 rate, leaked-counter, and watchdog alerts ([#569](https://github.com/dryvist/ansible-splunk/issues/569)) ([bf909bf](https://github.com/dryvist/ansible-splunk/commit/bf909bf05ba6b132d64313af782f3b0df674892a))

## [0.74.1](https://github.com/dryvist/ansible-splunk/compare/v0.74.0...v0.74.1) (2026-09-12)


### Bug Fixes

* **runner:** retry the token revoke and read the archive credential as the run identity ([#571](https://github.com/dryvist/ansible-splunk/issues/571)) ([6e3a8bf](https://github.com/dryvist/ansible-splunk/commit/6e3a8bfefd12a51e2ea8937f14016226283c112e))

## [0.74.0](https://github.com/dryvist/ansible-splunk/compare/v0.73.2...v0.74.0) (2026-09-12)


### Features

* **splunk_docker:** replace per-index silence detectors with a gap detector ([#567](https://github.com/dryvist/ansible-splunk/issues/567)) ([b8e7f49](https://github.com/dryvist/ansible-splunk/commit/b8e7f4920ab4301f471b306c14b1f6e4142904e2))

## [0.73.2](https://github.com/dryvist/ansible-splunk/compare/v0.73.1...v0.73.2) (2026-09-12)


### Bug Fixes

* **splunk_docker:** post every wanted saved-search setting when any differs ([#564](https://github.com/dryvist/ansible-splunk/issues/564)) ([ae8497c](https://github.com/dryvist/ansible-splunk/commit/ae8497cd2d0f8c67856e176dc145c160618471e0))

## [0.73.1](https://github.com/dryvist/ansible-splunk/compare/v0.73.0...v0.73.1) (2026-09-12)


### Bug Fixes

* **runner:** fall back to the ansible identity when semaphore login fails ([#563](https://github.com/dryvist/ansible-splunk/issues/563)) ([660f080](https://github.com/dryvist/ansible-splunk/commit/660f080f7df53e491e50c6f798d5fe6c20028a37))

## [0.73.0](https://github.com/dryvist/ansible-splunk/compare/v0.72.1...v0.73.0) (2026-09-12)


### Features

* **runner:** authenticate as the execution plane's own identity when its credential is present ([#561](https://github.com/dryvist/ansible-splunk/issues/561)) ([2f5b4a4](https://github.com/dryvist/ansible-splunk/commit/2f5b4a44f5cef20b1237221b54830238067d14bc))

## [0.72.1](https://github.com/dryvist/ansible-splunk/compare/v0.72.0...v0.72.1) (2026-09-12)


### Bug Fixes

* **splunk_docker:** build ingress URLs from the ingress subdomain, not the apex ([1f100f4](https://github.com/dryvist/ansible-splunk/commit/1f100f4efc4acc5f35295c9f0998de05d7f6ac66))
* **splunk_docker:** build ingress URLs from the ingress subdomain, not the apex ([354a045](https://github.com/dryvist/ansible-splunk/commit/354a0455256c08fca6a4957ca95ecd07c2b1dc33))

## [0.72.0](https://github.com/dryvist/ansible-splunk/compare/v0.71.2...v0.72.0) (2026-09-11)


### Features

* **splunk:** apply saved-search overrides through the REST API ([239a1ae](https://github.com/dryvist/ansible-splunk/commit/239a1ae1d7a00c4608bb4600022ff017bd351a50))


### Bug Fixes

* **splunk:** declare saved-search overrides in inventory, not role defaults ([b5a89e5](https://github.com/dryvist/ansible-splunk/commit/b5a89e52c1e1ae071b4a813106d192b2745fbe9f))

## [0.71.2](https://github.com/dryvist/ansible-splunk/compare/v0.71.1...v0.71.2) (2026-09-11)


### Bug Fixes

* **splunk_docker:** pin the image so a version bump is actually pulled ([30470fe](https://github.com/dryvist/ansible-splunk/commit/30470fe6197b8aa5c8e6842e835b74fff60ba05c))

## [0.71.1](https://github.com/dryvist/ansible-splunk/compare/v0.71.0...v0.71.1) (2026-09-11)


### Bug Fixes

* **playbooks:** tag the Splunkbase mirror play so a converge can skip it ([#550](https://github.com/dryvist/ansible-splunk/issues/550)) ([a170892](https://github.com/dryvist/ansible-splunk/commit/a17089241bfe2bad8e613eee17e533a8d753c89b))

## [0.71.0](https://github.com/dryvist/ansible-splunk/compare/v0.70.4...v0.71.0) (2026-09-09)


### Features

* **splunk:** fail the converge on an auth token with an unmanaged owner ([#547](https://github.com/dryvist/ansible-splunk/issues/547)) ([f1395fe](https://github.com/dryvist/ansible-splunk/commit/f1395fed61410674331361abad35d9f7094502d6))

## [0.70.4](https://github.com/dryvist/ansible-splunk/compare/v0.70.3...v0.70.4) (2026-09-09)


### Bug Fixes

* **splunk:** declare the agent's role instead of borrowing a built-in ([#545](https://github.com/dryvist/ansible-splunk/issues/545)) ([739157e](https://github.com/dryvist/ansible-splunk/commit/739157eaddb7e444cf4c342269633fdc4f0a7945))

## [0.70.3](https://github.com/dryvist/ansible-splunk/compare/v0.70.2...v0.70.3) (2026-09-08)


### Bug Fixes

* **splunk:** give the agent identity search, not administration ([#543](https://github.com/dryvist/ansible-splunk/issues/543)) ([5a9cf71](https://github.com/dryvist/ansible-splunk/commit/5a9cf718bf2f8770001d05ad98fe80db6b3c8867))

## [0.70.2](https://github.com/dryvist/ansible-splunk/compare/v0.70.1...v0.70.2) (2026-09-08)


### Bug Fixes

* **splunk_docker:** reconcile the Enterprise license, and refuse an expired one ([#541](https://github.com/dryvist/ansible-splunk/issues/541)) ([685716f](https://github.com/dryvist/ansible-splunk/commit/685716f1288ce0c96c2f0ca0b8a2ac5e5b0d2651))

## [0.70.1](https://github.com/dryvist/ansible-splunk/compare/v0.70.0...v0.70.1) (2026-09-05)


### Bug Fixes

* **agents:** restore the trailing newline on AGENTS.md ([#538](https://github.com/dryvist/ansible-splunk/issues/538)) ([941b912](https://github.com/dryvist/ansible-splunk/commit/941b91264d0ccae6f8e6c23aa110129bfdcc6dbb))

## [0.70.0](https://github.com/dryvist/ansible-splunk/compare/v0.69.1...v0.70.0) (2026-09-05)


### Features

* **splunk_docker:** declare the clickhouse and phoenix indexes ([#535](https://github.com/dryvist/ansible-splunk/issues/535)) ([af96b8b](https://github.com/dryvist/ansible-splunk/commit/af96b8bb2c1c6c51c218586e5c9acfc5201d93c5))

## [0.69.1](https://github.com/dryvist/ansible-splunk/compare/v0.69.0...v0.69.1) (2026-09-04)


### Bug Fixes

* **splunk_docker:** fall back to dig for object-storage DNS on macOS ([1d50f96](https://github.com/dryvist/ansible-splunk/commit/1d50f96702960208ff963f62b735b6746831e72f))
* **splunk_docker:** MCP 2.0 ACCEPTED assert and guest S3 DNS ([f0082df](https://github.com/dryvist/ansible-splunk/commit/f0082dfa8ba00ea68ae7060d317610fca9fac6f4))
* **splunk_docker:** MCP 2.0 ACCEPTED assert, resolve S3 DNS for guests ([a3c6d8f](https://github.com/dryvist/ansible-splunk/commit/a3c6d8fb883f06bc64a4601ad1e7a774a5c55df8))
* **splunk_docker:** set pipefail in object-storage DNS lookup ([291c3d2](https://github.com/dryvist/ansible-splunk/commit/291c3d28662dba40e0efafe77d22e9375099d6bb))

## [0.69.0](https://github.com/dryvist/ansible-splunk/compare/v0.68.7...v0.69.0) (2026-09-04)


### Features

* **splunk_docker:** register Splunkbase Add-on Builder app 2962 ([6114ebd](https://github.com/dryvist/ansible-splunk/commit/6114ebd33387e2f214b5a545ce3f654e4b49248b))
* **splunk_docker:** track Splunk Add-on Builder (2962) ([76634a7](https://github.com/dryvist/ansible-splunk/commit/76634a74924ef3067c298a17e6295000b14ca012))
* **splunk_docker:** track Splunk Add-on Builder (2962) and ignore .worktrees ([c5927eb](https://github.com/dryvist/ansible-splunk/commit/c5927eb81426ab6714e8e072a2c593bd45a950a5))

## [0.68.7](https://github.com/dryvist/ansible-splunk/compare/v0.68.6...v0.68.7) (2026-09-04)


### Bug Fixes

* **sync-splunkbase:** harden review feedback on empty S3 JSON and schema ([fc9f1e4](https://github.com/dryvist/ansible-splunk/commit/fc9f1e4de9f74a441ee68bc2c8a4498ddbd30891))

## [0.68.6](https://github.com/dryvist/ansible-splunk/compare/v0.68.5...v0.68.6) (2026-09-03)


### Bug Fixes

* **validate:** use playbook_dir in defaults include_vars path ([#526](https://github.com/dryvist/ansible-splunk/issues/526)) ([ee2ec67](https://github.com/dryvist/ansible-splunk/commit/ee2ec6709c6111ab02bde1195fb81ab8dbf12b65))

## [0.68.5](https://github.com/dryvist/ansible-splunk/compare/v0.68.4...v0.68.5) (2026-09-03)


### Bug Fixes

* **splunk_docker:** install the official Slack Notification Alert app ([0e83ae8](https://github.com/dryvist/ansible-splunk/commit/0e83ae8c874d6fc0474c77764ab08b82c759e01f))
* **splunk_docker:** install the official Slack Notification Alert app ([9443270](https://github.com/dryvist/ansible-splunk/commit/94432705025dc9b6281e8ea0535da5d095231530))

## [0.68.4](https://github.com/dryvist/ansible-splunk/compare/v0.68.3...v0.68.4) (2026-09-03)


### Bug Fixes

* **splunk_docker:** deliver Slack alerts via the built-in webhook action ([b497bce](https://github.com/dryvist/ansible-splunk/commit/b497bcefb05c1b9eb675db2365d7feed9660f14d))
* **splunk_docker:** deliver Slack alerts via the built-in webhook action ([6b1367c](https://github.com/dryvist/ansible-splunk/commit/6b1367cd09bb190f6d82acb583c1e47e8ae7d2c6))
* **splunk_docker:** make the Zammad delivery gate loud, not aspirational ([f5788a9](https://github.com/dryvist/ansible-splunk/commit/f5788a9da44a3d4b5e8542403e9e3efadaa501b2))

## [0.68.3](https://github.com/dryvist/ansible-splunk/compare/v0.68.2...v0.68.3) (2026-09-03)


### Bug Fixes

* **splunk_docker:** use live time, not a stale gathered fact, for token eligibility ([e14688c](https://github.com/dryvist/ansible-splunk/commit/e14688c51e37d8af31c72faa3c6526557d086e48))
* **splunk_docker:** use live time, not a stale gathered fact, for token eligibility ([966641f](https://github.com/dryvist/ansible-splunk/commit/966641f6337469fc1d094092b2c8b01f0e9fe43a))

## [0.68.2](https://github.com/dryvist/ansible-splunk/compare/v0.68.1...v0.68.2) (2026-09-02)


### Bug Fixes

* **splunk_docker:** fail the converge on an unset alert gate or a missing detector index ([62b3a43](https://github.com/dryvist/ansible-splunk/commit/62b3a43a68ddb2174a88d58e6a909975c8681e85))

## [0.68.1](https://github.com/dryvist/ansible-splunk/compare/v0.68.0...v0.68.1) (2026-09-02)


### Bug Fixes

* **splunk_docker:** dedupe voter-health silence detection, fix total-silence blind spot ([9680553](https://github.com/dryvist/ansible-splunk/commit/9680553b93dc1b2f864f73c922e0d0e06c8581ac))
* **splunk_docker:** dedupe voter-health silence detection, fix total-silence blind spot ([9357680](https://github.com/dryvist/ansible-splunk/commit/93576805a9f98064b1e2cfdea3d219fe2d34035b))

## [0.68.0](https://github.com/dryvist/ansible-splunk/compare/v0.67.1...v0.68.0) (2026-09-02)


### Features

* **alerts:** OpenBao privileged-use, audit/snapshot/voter silence, and raft quorum alerts ([93e0201](https://github.com/dryvist/ansible-splunk/commit/93e02013a76eb680dcc41bbca26e9d5196a69c4f))
* **alerts:** OpenBao privileged-use, snapshot silence, and raft quorum alerts ([520e74e](https://github.com/dryvist/ansible-splunk/commit/520e74eee67346256e78c380c8046b08e237a33d))

## [0.67.1](https://github.com/dryvist/ansible-splunk/compare/v0.67.0...v0.67.1) (2026-09-02)


### Bug Fixes

* **splunk:** let the audit-trail silence detector see a real outage ([#510](https://github.com/dryvist/ansible-splunk/issues/510)) ([aed1eaf](https://github.com/dryvist/ansible-splunk/commit/aed1eaf8e1ae9457fa49dfd21eb35381967018a8))

## [0.67.0](https://github.com/dryvist/ansible-splunk/compare/v0.66.0...v0.67.0) (2026-09-02)


### Features

* **indexes:** add the ai_usage index for agent OTLP log records ([#508](https://github.com/dryvist/ansible-splunk/issues/508)) ([84c248a](https://github.com/dryvist/ansible-splunk/commit/84c248a2d18419c650f7f36883c336040cb792b1))

## [0.66.0](https://github.com/dryvist/ansible-splunk/compare/v0.65.0...v0.66.0) (2026-09-01)


### Features

* **cluster:** apply the Splunk Enterprise license on every converge ([#506](https://github.com/dryvist/ansible-splunk/issues/506)) ([6d373cb](https://github.com/dryvist/ansible-splunk/commit/6d373cb46a15515288ac78ed49c20bc11a75a03c))

## [0.65.0](https://github.com/dryvist/ansible-splunk/compare/v0.64.2...v0.65.0) (2026-09-01)


### Features

* **splunk_docker:** add semaphore Splunk index ([#503](https://github.com/dryvist/ansible-splunk/issues/503)) ([84eca0c](https://github.com/dryvist/ansible-splunk/commit/84eca0c400a1381969149ee5d586cabf7fb2e9b6))

## [0.64.2](https://github.com/dryvist/ansible-splunk/compare/v0.64.1...v0.64.2) (2026-08-25)


### Bug Fixes

* **splunk_docker:** bind every index to a Splunk volume ([#500](https://github.com/dryvist/ansible-splunk/issues/500)) ([25c7011](https://github.com/dryvist/ansible-splunk/commit/25c7011c2f3b91774a34c20f7edc5c465d950ad4))

## [0.64.1](https://github.com/dryvist/ansible-splunk/compare/v0.64.0...v0.64.1) (2026-08-23)


### Bug Fixes

* **splunk_docker:** point the Mac detectors at sourcetypes that exist ([#495](https://github.com/dryvist/ansible-splunk/issues/495)) ([5c005ec](https://github.com/dryvist/ansible-splunk/commit/5c005ec821ea771bc4993d0dd6a580f91e53035c))

## [0.64.0](https://github.com/dryvist/ansible-splunk/compare/v0.63.0...v0.64.0) (2026-08-23)


### ⚠ BREAKING CHANGES

* **splunk_docker:** savedsearches/00-macros.j2 and alert_deliver() are removed. A fragment still calling the macro fails to render.

### Features

* **splunk_docker:** default every saved search to Slack + Zammad ([#489](https://github.com/dryvist/ansible-splunk/issues/489)) ([17420eb](https://github.com/dryvist/ansible-splunk/commit/17420ebdf04700a7c19bc5bd319734a3a5889c18))

## [0.63.0](https://github.com/dryvist/ansible-splunk/compare/v0.62.0...v0.63.0) (2026-08-23)


### Features

* **splunk:** add Mac-health detectors ([#490](https://github.com/dryvist/ansible-splunk/issues/490)) ([352dbbd](https://github.com/dryvist/ansible-splunk/commit/352dbbdf9850470b4b1040fed6665b3435f6729f))

## [0.62.0](https://github.com/dryvist/ansible-splunk/compare/v0.61.3...v0.62.0) (2026-08-23)


### Features

* **splunk_docker:** lift the alerting cutover gate, enable all detectors ([#491](https://github.com/dryvist/ansible-splunk/issues/491)) ([14fb22d](https://github.com/dryvist/ansible-splunk/commit/14fb22d7f31987e1e4062e1a27fa656e879b39c9))

## [0.61.3](https://github.com/dryvist/ansible-splunk/compare/v0.61.2...v0.61.3) (2026-08-17)


### Bug Fixes

* **splunk_docker:** fail fast on a failed HEC query, avoid unsafe dot access ([a3bb678](https://github.com/dryvist/ansible-splunk/commit/a3bb678bdbd51cbea5ea1c2dd23d31b7c41f365e))
* **splunk_docker:** repair pre-role index-combine reference, add HEC stanza completeness check ([b3a46b7](https://github.com/dryvist/ansible-splunk/commit/b3a46b7b918aaf76d2d4a0d62f6ff5a9c65c12fe))
* **splunk_docker:** repair pre-role index-combine reference, add HEC stanza completeness check ([#484](https://github.com/dryvist/ansible-splunk/issues/484)) ([51de9e3](https://github.com/dryvist/ansible-splunk/commit/51de9e3a9874f8ecf76fa82c6d4585d6fb15bbd8))
* **splunk_docker:** satisfy ansible-lint on the completeness check ([3d452f0](https://github.com/dryvist/ansible-splunk/commit/3d452f0396591d0646716f0386ec181ecef4011b))

## [0.61.2](https://github.com/dryvist/ansible-splunk/compare/v0.61.1...v0.61.2) (2026-08-16)


### Bug Fixes

* **splunk_docker:** make HEC_NAMESPACE required, not silently optional ([#482](https://github.com/dryvist/ansible-splunk/issues/482)) ([a408c41](https://github.com/dryvist/ansible-splunk/commit/a408c412202c501dec3a68c52f2ea78426a2c48d))

## [0.61.1](https://github.com/dryvist/ansible-splunk/compare/v0.61.0...v0.61.1) (2026-08-07)


### Bug Fixes

* **splunk:** keep the newline after the search line so detectors can parse ([#479](https://github.com/dryvist/ansible-splunk/issues/479)) ([202c85a](https://github.com/dryvist/ansible-splunk/commit/202c85aa493d57617bb4835462a5c6773bf374e1))

## [0.61.0](https://github.com/dryvist/ansible-splunk/compare/v0.60.0...v0.61.0) (2026-08-07)


### ⚠ BREAKING CHANGES

* **sync-splunkbase:** the controller now needs `aws` on PATH instead of the previous object-storage client.

### Features

* add ai and claude Splunk indexes ([#24](https://github.com/dryvist/ansible-splunk/issues/24)) ([a240deb](https://github.com/dryvist/ansible-splunk/commit/a240deb625a5bdced46de42a30c0013ac63f0290))
* add AI merge gate and Copilot setup steps ([#119](https://github.com/dryvist/ansible-splunk/issues/119)) ([a6547da](https://github.com/dryvist/ansible-splunk/commit/a6547da10c472819a05e3e0e4161960257f1c62c))
* add AI PR care caller (dep review + release highlights) ([#292](https://github.com/dryvist/ansible-splunk/issues/292)) ([60e647d](https://github.com/dryvist/ansible-splunk/commit/60e647ddfa0c4aa639a995771c2fc0eecbbf8045))
* add daily repo health audit agentic workflow ([#91](https://github.com/dryvist/ansible-splunk/issues/91)) ([d7e0880](https://github.com/dryvist/ansible-splunk/commit/d7e08806a03481984477c529b8a1da68b9e80c88))
* add gemini, openai, and vscode splunk indexes ([#72](https://github.com/dryvist/ansible-splunk/issues/72)) ([8a7116b](https://github.com/dryvist/ansible-splunk/commit/8a7116b62f6566b357244a8800bda1ad9d92682f))
* add gh-aw agentic workflows for CI, security, and moderation ([#61](https://github.com/dryvist/ansible-splunk/issues/61)) ([75ad4bc](https://github.com/dryvist/ansible-splunk/commit/75ad4bcbf6d0e3733d93654e12429395c81727ee))
* add JRE-21 and Splunk DB Connect ([#30](https://github.com/dryvist/ansible-splunk/issues/30)) ([b682eab](https://github.com/dryvist/ansible-splunk/commit/b682eabf173da9663ad00ef82cd418dc77903b83))
* add MCP client config, best practices docs, and splunk.splunk role ([#51](https://github.com/dryvist/ansible-splunk/issues/51)) ([2791192](https://github.com/dryvist/ansible-splunk/commit/2791192419557a19b3b96560ba45bc0955a0e529))
* add MinIO artifact store + propagate terraform_data to all hosts ([#124](https://github.com/dryvist/ansible-splunk/issues/124)) ([804eb55](https://github.com/dryvist/ansible-splunk/commit/804eb55dc49aeea7561db51375c5c9efae4f6d6e))
* add MinIO artifact store for custom add-on downloads ([#118](https://github.com/dryvist/ansible-splunk/issues/118)) ([20a1efe](https://github.com/dryvist/ansible-splunk/commit/20a1efeae4e451eb8fc132a460a1883ca42b8d12))
* add PSC, MLTK, and DSDL validation checks ([#49](https://github.com/dryvist/ansible-splunk/issues/49)) ([c9338d5](https://github.com/dryvist/ansible-splunk/commit/c9338d57d489750a1d5d25103febaad9998d6d9d))
* add scheduled AI workflow callers ([#69](https://github.com/dryvist/ansible-splunk/issues/69)) ([b04201e](https://github.com/dryvist/ansible-splunk/commit/b04201e35b6d76ae63f1bdf3aad4915033659a83))
* add AI Observability packages v1.0.0 ([#86](https://github.com/dryvist/ansible-splunk/issues/86)) ([cd61bba](https://github.com/dryvist/ansible-splunk/commit/cd61bbad03534d86920bbdd26783aa5bbdd49a7f))
* adopt conventional branch standard (feature/, bugfix/, chore/) ([#66](https://github.com/dryvist/ansible-splunk/issues/66)) ([0702858](https://github.com/dryvist/ansible-splunk/commit/0702858d7267d996ee33d36ba926357cff52d586))
* **alerts:** add data-driven per-index silence detectors ([#304](https://github.com/dryvist/ansible-splunk/issues/304)) ([1991880](https://github.com/dryvist/ansible-splunk/commit/199188037aba5ecc3a2edb5d835b68d4b052978e))
* **alerts:** ntfy + Slack delivery, repoint LLM router alerts at live data ([#342](https://github.com/dryvist/ansible-splunk/issues/342)) ([0f10cbb](https://github.com/dryvist/ansible-splunk/commit/0f10cbb784a882fd43709bdca4365f1c61acfbd5))
* **alerts:** per-host LLM silence + LiteLLM router and model-eval alerts ([#294](https://github.com/dryvist/ansible-splunk/issues/294)) ([2dd80c4](https://github.com/dryvist/ansible-splunk/commit/2dd80c4ccafa72cb441b628ff2f87167151f787e))
* auto-configure DB Connect JAVA_HOME ([#52](https://github.com/dryvist/ansible-splunk/issues/52)) ([e0fd0d5](https://github.com/dryvist/ansible-splunk/commit/e0fd0d52d8ad5c10d5361fb7f7db0365ddde1327))
* **ci:** re-validate inventory data contract on upstream release ([#275](https://github.com/dryvist/ansible-splunk/issues/275)) ([398b9f7](https://github.com/dryvist/ansible-splunk/commit/398b9f7a2b16b54bc4ea062e32952f54588907ba))
* **cluster:** Splunk-native HA cluster topology and converge ([#376](https://github.com/dryvist/ansible-splunk/issues/376)) ([b33ef94](https://github.com/dryvist/ansible-splunk/commit/b33ef94eeef9d1d03870cb383b077169cc0667d2))
* Complete Splunk automation migration from terraform-proxmox ([#3](https://github.com/dryvist/ansible-splunk/issues/3)) ([86f6ca0](https://github.com/dryvist/ansible-splunk/commit/86f6ca06fc08d8c9ade01cb097f4068825545195))
* configure HEC token via inputs.conf template ([#31](https://github.com/dryvist/ansible-splunk/issues/31)) ([74cc915](https://github.com/dryvist/ansible-splunk/commit/74cc91569805c84beb10bcf2cdad0e1c9194ebd2))
* consolidate Splunk Docker deployment from ansible-proxmox-apps ([a1475a8](https://github.com/dryvist/ansible-splunk/commit/a1475a8e3fb3cd23e97b67dfe1354fc7d0feba8e))
* **cspell:** migrate to shared org-wide dictionary hierarchy ([6c639c0](https://github.com/dryvist/ansible-splunk/commit/6c639c0210f5c0ff7f88d3553c1e54b9e758f02b))
* deploy Splunk MCP Server for AI assistant integration ([#50](https://github.com/dryvist/ansible-splunk/issues/50)) ([0ff84fa](https://github.com/dryvist/ansible-splunk/commit/0ff84fa8ba8adfc21d703cd7778daaf17307e37c))
* disable automatic triggers on Claude-executing workflows ([b1f34ce](https://github.com/dryvist/ansible-splunk/commit/b1f34ce0b06559ceaca650cc6ef7f0a9baf71d6f))
* download AI Observability add-ons from GitHub Releases automatically ([#89](https://github.com/dryvist/ansible-splunk/issues/89)) ([81565a0](https://github.com/dryvist/ansible-splunk/commit/81565a04e8f3ab5f05a69b3f1bfa7b1c201313ad))
* enforce required Splunk apps with fail-fast validation ([#90](https://github.com/dryvist/ansible-splunk/issues/90)) ([c13e27d](https://github.com/dryvist/ansible-splunk/commit/c13e27d24bf94f94122ac44f1785822a80f33cd7))
* **hec:** allow per-token extra target indexes via extra_hec_indexes ([#302](https://github.com/dryvist/ansible-splunk/issues/302)) ([3193361](https://github.com/dryvist/ansible-splunk/commit/31933615be8556425e47c803df864aa4d884f61a))
* **hec:** decouple legacy token from namespace; use core to_uuid ([#256](https://github.com/dryvist/ansible-splunk/issues/256)) ([b80d1d4](https://github.com/dryvist/ansible-splunk/commit/b80d1d4560923579caa7e298ab62375d2b6537e6))
* **indexes:** add llm index + pipeline-silence and manager-panic alerts ([#246](https://github.com/dryvist/ansible-splunk/issues/246)) ([3283b30](https://github.com/dryvist/ansible-splunk/commit/3283b30949e8a5d425a8f9193bf369addd45733e))
* **indexes:** add monitoring-program indexes and dedupe unifi_metrics ([#301](https://github.com/dryvist/ansible-splunk/issues/301)) ([f2959a9](https://github.com/dryvist/ansible-splunk/commit/f2959a92151e2aeca9a61e073cbe311bcd0a7aae))
* **indexes:** add netflow index for NetFlow/IPFIX data ([#16](https://github.com/dryvist/ansible-splunk/issues/16)) ([7b2435b](https://github.com/dryvist/ansible-splunk/commit/7b2435b48aadb7c646bf33081215c133b256b2d2))
* **indexes:** add netmon index with 90-day retention ([#244](https://github.com/dryvist/ansible-splunk/issues/244)) ([c44a1d8](https://github.com/dryvist/ansible-splunk/commit/c44a1d89cd224a911bccd726f9083d49dbe3c655))
* **indexes:** add unifi_metrics + make unifi_metrics/netmon metric-datatype ([#255](https://github.com/dryvist/ansible-splunk/issues/255)) ([0f10945](https://github.com/dryvist/ansible-splunk/commit/0f109459fe1ade183f40fa67996034cef1baaa76))
* **indexes:** add unifi_metrics index (90-day) for UniFi controller telemetry ([#253](https://github.com/dryvist/ansible-splunk/issues/253)) ([8d00e33](https://github.com/dryvist/ansible-splunk/commit/8d00e3340dd54fb59d7a22e9f65bb77aad21e933))
* **inventory:** make S3 the sole live inventory source ([68492c2](https://github.com/dryvist/ansible-splunk/commit/68492c24868090d1f1cd9ea894604697c1fc9e47))
* **inventory:** resolve inventory S3-first via amazon.aws; DNS-first static fallback ([#249](https://github.com/dryvist/ansible-splunk/issues/249)) ([c3c26a8](https://github.com/dryvist/ansible-splunk/commit/c3c26a8caa56852eba7851739987ae5478405032))
* **ntp:** vendor ntp role and configure Splunk VM client ([#203](https://github.com/dryvist/ansible-splunk/issues/203)) ([4a464a3](https://github.com/dryvist/ansible-splunk/commit/4a464a346ec449d99ace163286182eb6d56a7cb8)), closes [#200](https://github.com/dryvist/ansible-splunk/issues/200)
* per-index HEC tokens via UUID v5 derivation ([8baabc3](https://github.com/dryvist/ansible-splunk/commit/8baabc3288fa4f3ebcdbf09b2d98a2a5e72cc702))
* pipeline sync - standardize env vars, fix HEC config ([#19](https://github.com/dryvist/ansible-splunk/issues/19)) ([f54ed53](https://github.com/dryvist/ansible-splunk/commit/f54ed53341ce3e13f4a63c0b5a91630a3560045b))
* refactor app management with Splunkbase registry and expose management port ([#48](https://github.com/dryvist/ansible-splunk/issues/48)) ([9331708](https://github.com/dryvist/ansible-splunk/commit/93317082f189579620c09a89d41032e0d701c24e))
* **renovate:** extend shared preset, remove duplicated rules ([7a21afb](https://github.com/dryvist/ansible-splunk/commit/7a21afb124a8c96e1f7f3670dfedcdd349521560))
* **scripts:** mint short-lived SSH certificates from the OpenBao CA in run-ansible.sh ([#349](https://github.com/dryvist/ansible-splunk/issues/349)) ([6a40a0a](https://github.com/dryvist/ansible-splunk/commit/6a40a0a912fe1abbcff8cc4c62a9ac850e7bec06))
* **splunk_docker:** add dedicated hermes index ([#357](https://github.com/dryvist/ansible-splunk/issues/357)) ([8baf82a](https://github.com/dryvist/ansible-splunk/commit/8baf82a03ad50167ba02ecbf281ab62912f0f4e5))
* **splunk_docker:** add LLM surface silence detectors and a freshness report ([#468](https://github.com/dryvist/ansible-splunk/issues/468)) ([857ed47](https://github.com/dryvist/ansible-splunk/commit/857ed471bfe3e33599b0c418d8451293f035c880))
* **splunk_docker:** add mac_perf index ([#184](https://github.com/dryvist/ansible-splunk/issues/184)) ([6acc906](https://github.com/dryvist/ansible-splunk/commit/6acc9069266771e24050f79f2eedb2e1aaa3303c))
* **splunk_docker:** add os_proxmox and os_ai to decompose the os catch-all ([#390](https://github.com/dryvist/ansible-splunk/issues/390)) ([c3e28a2](https://github.com/dryvist/ansible-splunk/commit/c3e28a2ac338e656f72900cb4c6771311f75c8aa))
* **splunk_docker:** add otel_traces index for OTLP trace spans ([#379](https://github.com/dryvist/ansible-splunk/issues/379)) ([4f8a618](https://github.com/dryvist/ansible-splunk/commit/4f8a61872606d9b0308b28f13cec1c09109fc8fa))
* **splunk_docker:** archive frozen buckets instead of deleting them ([#386](https://github.com/dryvist/ansible-splunk/issues/386)) ([7a1deca](https://github.com/dryvist/ansible-splunk/commit/7a1decaeb39bdc36c36941f7863b16f12ad032cd))
* **splunk_docker:** dedicated index per AI Docker service (7 new indexes) ([#473](https://github.com/dryvist/ansible-splunk/issues/473)) ([d327353](https://github.com/dryvist/ansible-splunk/commit/d3273537256875b5cf4991e79a037b896385f8c1))
* **splunk_docker:** Hermes delivery SLO alert (INC-17088) ([#355](https://github.com/dryvist/ansible-splunk/issues/355)) ([7c30d37](https://github.com/dryvist/ansible-splunk/commit/7c30d372fcf5cb7aa9a91730661a28c57d6d7f20))
* **splunk_docker:** hot_warm/cold volume tiering with a capacity preflight ([#384](https://github.com/dryvist/ansible-splunk/issues/384)) ([8eee970](https://github.com/dryvist/ansible-splunk/commit/8eee970f776bbe22777b2e62344d1ad0077a578f))
* **splunk_docker:** raise firewall and unifi index caps to round values ([#417](https://github.com/dryvist/ansible-splunk/issues/417)) ([7cc2595](https://github.com/dryvist/ansible-splunk/commit/7cc2595cf8d4dd7741e188d26f11a3029bad4af5))
* **splunk_docker:** tag the alerting tasks so a converge can scope to them ([#470](https://github.com/dryvist/ansible-splunk/issues/470)) ([dabfa0e](https://github.com/dryvist/ansible-splunk/commit/dabfa0eabc6ba8949ecd7f4383664062e1703ee7))
* **splunk_docker:** wire TA-slack-add-on-for-splunk into addons registry ([#186](https://github.com/dryvist/ansible-splunk/issues/186)) ([f93e5e0](https://github.com/dryvist/ansible-splunk/commit/f93e5e01b8d2f1c763d1740c9454e61a0e7fa05b))
* **splunk:** add hardware telemetry index + disk-failure alerts ([#374](https://github.com/dryvist/ansible-splunk/issues/374)) ([e88d206](https://github.com/dryvist/ansible-splunk/commit/e88d2066197de97b02e8859ea5db84d6cb2807ab))
* **splunk:** add macOS Cribl Edge silence-detector saved search ([774cdf2](https://github.com/dryvist/ansible-splunk/commit/774cdf2f857b4cce9521975f1b0f3e8b941e373f))
* **splunk:** add os_metrics metric index for host OS telemetry ([#363](https://github.com/dryvist/ansible-splunk/issues/363)) ([a3b311d](https://github.com/dryvist/ansible-splunk/commit/a3b311df9c1abdcd65c2c1235c2221a00cc00862))
* **splunk:** add Splunkbase 8278 registry entry ([#298](https://github.com/dryvist/ansible-splunk/issues/298)) ([3667421](https://github.com/dryvist/ansible-splunk/commit/3667421415fde94c55b6e8b8146fda6c5e6f41a5))
* **splunk:** add TA Studio splunkbase app ([#331](https://github.com/dryvist/ansible-splunk/issues/331)) ([891ddae](https://github.com/dryvist/ansible-splunk/commit/891ddaebab78b26011fb0c92a634ac9e90dd5294))
* **splunk:** add Traefik Splunkbase app ([#324](https://github.com/dryvist/ansible-splunk/issues/324)) ([df3ee3b](https://github.com/dryvist/ansible-splunk/commit/df3ee3bcb2a8a74a19b9530831a6c7f77ae8eb55))
* **splunk:** add workstation index ([#448](https://github.com/dryvist/ansible-splunk/issues/448)) ([50017b8](https://github.com/dryvist/ansible-splunk/commit/50017b88ccf8667339188ea8581a899bdd120463))
* **splunk:** alert on raw sector-counter movement, not just standing counts ([#453](https://github.com/dryvist/ansible-splunk/issues/453)) ([0f1bc4d](https://github.com/dryvist/ansible-splunk/commit/0f1bc4dbb58a52cb8ded73480c68bf2d19318f06))
* **splunk:** always-latest Splunkbase apps, air-gapped; fix install-once ([4096c02](https://github.com/dryvist/ansible-splunk/commit/4096c020f614e5122d64329a1ad82f8770636c77))
* **splunk:** archive Splunkbase release history ([#422](https://github.com/dryvist/ansible-splunk/issues/422)) ([9d6fec3](https://github.com/dryvist/ansible-splunk/commit/9d6fec30377b40a0b5cb363d4c770d1cfbf43f24))
* **splunk:** bench verdict-maturity + score-trend reports from mlx:bench feed ([#333](https://github.com/dryvist/ansible-splunk/issues/333)) ([23a3069](https://github.com/dryvist/ansible-splunk/commit/23a306977b152795f5ebcdf3aa1a58cb27d32a7a))
* **splunk:** cap the index volumes now the archive is proven ([#430](https://github.com/dryvist/ansible-splunk/issues/430)) ([7f9b513](https://github.com/dryvist/ansible-splunk/commit/7f9b513cfb48ef873a2a90cc3139fb310a719602))
* **splunk:** create the ansible index and deploy pipeline-staleness alerts ([#456](https://github.com/dryvist/ansible-splunk/issues/456)) ([f88eac1](https://github.com/dryvist/ansible-splunk/commit/f88eac1251fb0fb90c17d973f6c6caa292be805a))
* **splunk:** enable Splunk MCP token publish to OpenBao ([#345](https://github.com/dryvist/ansible-splunk/issues/345)) ([9850503](https://github.com/dryvist/ansible-splunk/commit/9850503b7d5d0473d44405227dae92b353ba02ff))
* **splunk:** enable the frozen-bucket archive ([#391](https://github.com/dryvist/ansible-splunk/issues/391)) ([381acec](https://github.com/dryvist/ansible-splunk/commit/381acecff58833ff14a1e851745d011f7d99dd5b))
* **splunk:** MinIO add-on registry + Splunkbase auto-sync ([7364448](https://github.com/dryvist/ansible-splunk/commit/736444891f658d374e85329b5fecb47cc5612a9d))
* **splunk:** mint per-user auth tokens for MCP service accounts ([#309](https://github.com/dryvist/ansible-splunk/issues/309)) ([74f68cb](https://github.com/dryvist/ansible-splunk/commit/74f68cb35ed1856a9808fbd467397388fa7a4d69))
* **splunk:** netflow index -&gt; 90-day retention + 50 GB cap ([#251](https://github.com/dryvist/ansible-splunk/issues/251)) ([65d14e7](https://github.com/dryvist/ansible-splunk/commit/65d14e7454c1d27be698ad9bef6eed6f06835011))
* **splunk:** night-cluster rank-error + idle-cluster saved searches ([5fedef0](https://github.com/dryvist/ansible-splunk/commit/5fedef0015664e8f9012209dab8efaaba46a4fd8))
* **splunk:** publish MCP credentials to OpenBao ([#341](https://github.com/dryvist/ansible-splunk/issues/341)) ([2550bbc](https://github.com/dryvist/ansible-splunk/commit/2550bbcd18e5e4ace7ce8f74a398b0f579f8e9ce))
* **splunk:** serving memory-headroom + Metal ceiling alerts ([#326](https://github.com/dryvist/ansible-splunk/issues/326)) ([bafb66e](https://github.com/dryvist/ansible-splunk/commit/bafb66eae47feae5ea22d20f08ada9eb307874f4))
* **splunk:** stage the otel_traces silence detector off the cutover gate ([#472](https://github.com/dryvist/ansible-splunk/issues/472)) ([456753a](https://github.com/dryvist/ansible-splunk/commit/456753a8da1ba4ee96b91ce1659930942ac30a6b))
* use shared OpenBao inventory resolver ([#339](https://github.com/dryvist/ansible-splunk/issues/339)) ([90f54e5](https://github.com/dryvist/ansible-splunk/commit/90f54e52f3ca586822f7efe509a1d0c516430104))


### Bug Fixes

* add automation bots to AI Moderator skip-bots ([#152](https://github.com/dryvist/ansible-splunk/issues/152)) ([7bbd048](https://github.com/dryvist/ansible-splunk/commit/7bbd0482ab672e0efab0f6e1db14e09a579d2ffc))
* add Nix dev shell tool execution rule ([#106](https://github.com/dryvist/ansible-splunk/issues/106)) ([3e3b08f](https://github.com/dryvist/ansible-splunk/commit/3e3b08f8e3236db17e3a230e2dc7c4278531a74b))
* add Python 3.9 for Splunk compatibility ([1f31a00](https://github.com/dryvist/ansible-splunk/commit/1f31a00839c9f0be7a22806eaf66e43869be2ddd))
* add python3-requests for community.docker modules ([fd53f27](https://github.com/dryvist/ansible-splunk/commit/fd53f277831bce17f41e8cd485448ec78880a9c1))
* add systemd restart policy for Docker daemon ([#108](https://github.com/dryvist/ansible-splunk/issues/108)) ([b7c1187](https://github.com/dryvist/ansible-splunk/commit/b7c118756c14b795138deba6deaeef33d57d2b9b))
* address CI failures ([e29fd74](https://github.com/dryvist/ansible-splunk/commit/e29fd745303d948f1947f93f6747b59c441ea037))
* address PR [#8](https://github.com/dryvist/ansible-splunk/issues/8) review feedback on Splunk Docker deployment ([416833d](https://github.com/dryvist/ansible-splunk/commit/416833db90c5a75bc47c65099f2eb5f155bef07a))
* allow all custom indexes in HEC token ([#32](https://github.com/dryvist/ansible-splunk/issues/32)) ([70e538c](https://github.com/dryvist/ansible-splunk/commit/70e538c9a13899061b1366be8f0e2df1ef64b958))
* **apps:** fail-soft guest-side add-on installs so config handlers still flush ([#308](https://github.com/dryvist/ansible-splunk/issues/308)) ([5935a27](https://github.com/dryvist/ansible-splunk/commit/5935a27faf223576e2e9aee95f19f3eb13aa8955))
* automate Splunkbase app downloads via REST API ([#115](https://github.com/dryvist/ansible-splunk/issues/115)) ([9129338](https://github.com/dryvist/ansible-splunk/commit/9129338fea7c85d80bb0b2cabf072a2cc04fbb7b))
* **ci:** add gh-aw-pin-refresh workflow and recompile lock files ([af66071](https://github.com/dryvist/ansible-splunk/commit/af6607151e1b8516e23a0301336a408ab069005b))
* **ci:** add pull-requests: write for release-please auto-approval ([#97](https://github.com/dryvist/ansible-splunk/issues/97)) ([c2112c1](https://github.com/dryvist/ansible-splunk/commit/c2112c1878dd6502c8fd029c5b0607334c13e135))
* **ci:** drop unused id-token: write from ci-fix.yml ([#450](https://github.com/dryvist/ansible-splunk/issues/450)) ([ae3a270](https://github.com/dryvist/ansible-splunk/commit/ae3a270655414a4d0e5076fa7805f247d5364b9d))
* **ci:** implement Merge Gatekeeper pattern with ci-gate ([#93](https://github.com/dryvist/ansible-splunk/issues/93)) ([90a173b](https://github.com/dryvist/ansible-splunk/commit/90a173b864aa175072e881a9fc6451bdc39eacaa))
* **ci:** install both requirements sections in the syntax-check job ([#427](https://github.com/dryvist/ansible-splunk/issues/427)) ([3c592da](https://github.com/dryvist/ansible-splunk/commit/3c592dab9da1811c66d7a31dafc80d02250fec96))
* **ci:** remove deprecated app-id secret passthrough ([6ef226f](https://github.com/dryvist/ansible-splunk/commit/6ef226f39bf5ab3dbd2674034d240d496524a476))
* **ci:** restore CI Fix auto-trigger as a thin cc-ci-fix wrapper ([ed61e6e](https://github.com/dryvist/ansible-splunk/commit/ed61e6e5b5aedb30301c2b417aa240f50d2fc948))
* **ci:** retarget reusable-workflow uses: refs to current org homes ([#230](https://github.com/dryvist/ansible-splunk/issues/230)) ([2ece34f](https://github.com/dryvist/ansible-splunk/commit/2ece34fb24bd40a3cc5dfecdd8f90186365c4afe))
* **ci:** use GitHub App token for release-please to trigger CI Gate ([#92](https://github.com/dryvist/ansible-splunk/issues/92)) ([4ac143f](https://github.com/dryvist/ansible-splunk/commit/4ac143f043c041d1640f3e1c190c9494ce043c21))
* complete pipeline sync - license, inventory paths, HEC config ([#20](https://github.com/dryvist/ansible-splunk/issues/20)) ([ce3ed22](https://github.com/dryvist/ansible-splunk/commit/ce3ed22b933e2885d3a17f4e1b190cebc57a7070))
* correct cloud.terraform version to 2.1.0 ([f01422e](https://github.com/dryvist/ansible-splunk/commit/f01422ec2f45a6b138dfbdb21f5968907f9fed9a))
* correct HEC protocol documentation from HTTP to HTTPS ([#95](https://github.com/dryvist/ansible-splunk/issues/95)) ([c91a757](https://github.com/dryvist/ansible-splunk/commit/c91a757958ebe4f1bdf847e339f527ec2a23ced2))
* correct MCP Server config and restore per-index HEC tokens ([#140](https://github.com/dryvist/ansible-splunk/issues/140)) ([24614d8](https://github.com/dryvist/ansible-splunk/commit/24614d8159f31385ccb793bc27a26ebb8fe4bced))
* **deps:** install both requirements sections, and ignore what they fetch ([#420](https://github.com/dryvist/ansible-splunk/issues/420)) ([6eaaff4](https://github.com/dryvist/ansible-splunk/commit/6eaaff40a9467c74cb946af6db9c3ba335380062))
* **deps:** refresh gh-aw action SHA pins ([88c409b](https://github.com/dryvist/ansible-splunk/commit/88c409b9c3286a4703f9d0f85ea064eb89f3ae8f))
* **deps:** refresh gh-aw action SHA pins ([#170](https://github.com/dryvist/ansible-splunk/issues/170)) ([8254d30](https://github.com/dryvist/ansible-splunk/commit/8254d300770f62f5ae64a126b12cae2969eae708))
* **deps:** refresh gh-aw action SHA pins ([#179](https://github.com/dryvist/ansible-splunk/issues/179)) ([9a3f9b8](https://github.com/dryvist/ansible-splunk/commit/9a3f9b8221bcd00efd5da693f0e503b3aa3b428f))
* **deps:** refresh gh-aw action SHA pins ([#188](https://github.com/dryvist/ansible-splunk/issues/188)) ([a884904](https://github.com/dryvist/ansible-splunk/commit/a884904cd6cf006d5e8437b44fb65e7c2e8e65fa))
* **deps:** refresh gh-aw action SHA pins ([#191](https://github.com/dryvist/ansible-splunk/issues/191)) ([c28e4d0](https://github.com/dryvist/ansible-splunk/commit/c28e4d0e7e40e13a8f08906a9cb3878d615870b3))
* **deps:** refresh gh-aw action SHA pins ([#194](https://github.com/dryvist/ansible-splunk/issues/194)) ([16a18fc](https://github.com/dryvist/ansible-splunk/commit/16a18fcc6600b245ed530fc3d48c0ba911254e73))
* **deps:** refresh gh-aw action SHA pins ([#197](https://github.com/dryvist/ansible-splunk/issues/197)) ([fe05bcd](https://github.com/dryvist/ansible-splunk/commit/fe05bcd80f991b34df205b4a6004773b11f6cae2))
* **deps:** refresh gh-aw action SHA pins ([#201](https://github.com/dryvist/ansible-splunk/issues/201)) ([944454a](https://github.com/dryvist/ansible-splunk/commit/944454a5377b87068c860da7595d7bf32496a039))
* **deps:** refresh gh-aw action SHA pins ([#205](https://github.com/dryvist/ansible-splunk/issues/205)) ([7a797bd](https://github.com/dryvist/ansible-splunk/commit/7a797bd7b022f3cb27f5ad10cba99f674db67f57))
* **deps:** refresh gh-aw action SHA pins ([#208](https://github.com/dryvist/ansible-splunk/issues/208)) ([64dc073](https://github.com/dryvist/ansible-splunk/commit/64dc073fd9a060e985bb6be9de980aa5670ed77b))
* **deps:** refresh gh-aw action SHA pins [aw:gh-aw-pin-refresh] ([#226](https://github.com/dryvist/ansible-splunk/issues/226)) ([fdc79a5](https://github.com/dryvist/ansible-splunk/commit/fdc79a538c1e2bf62b69804e975a2432f22df37e))
* **deps:** widen community.general ceiling to major (&lt;14.0.0) ([#265](https://github.com/dryvist/ansible-splunk/issues/265)) ([cde2389](https://github.com/dryvist/ansible-splunk/commit/cde2389d12800d78c6a2669515c720e3d5765dfd))
* disable internet access checks for air-gapped Splunk VM ([#23](https://github.com/dryvist/ansible-splunk/issues/23)) ([b37397e](https://github.com/dryvist/ansible-splunk/commit/b37397e448af0f844557dadd07116609c75ad188))
* **firewall:** disable guest iptables in favor of Proxmox firewall ([#14](https://github.com/dryvist/ansible-splunk/issues/14)) ([21a743e](https://github.com/dryvist/ansible-splunk/commit/21a743e4e7b265dd9ca9e8822e00dbb9479b8520))
* **gh-aw:** recompile agentic workflow lock files with v0.68.1 ([d83f93c](https://github.com/dryvist/ansible-splunk/commit/d83f93c7509937fa3ea53b308cfc7b8728601aae))
* grant contents: write for release-please workflow ([d5b6ec2](https://github.com/dryvist/ansible-splunk/commit/d5b6ec25392427b202cbb92a37bb8218f3dad977))
* **hec:** make per-index token activation work when HEC_NAMESPACE is set ([#260](https://github.com/dryvist/ansible-splunk/issues/260)) ([cee89e2](https://github.com/dryvist/ansible-splunk/commit/cee89e2045a93738eff98351198db2cbe04dbb52))
* **inventory:** correct splunk_vm key path in load_terraform.yml ([#25](https://github.com/dryvist/ansible-splunk/issues/25)) ([a747d47](https://github.com/dryvist/ansible-splunk/commit/a747d472d9e9edef1cc3aedabb088f95f93c453c))
* **inventory:** remove dead cloud.terraform plugin enable; scrub deleted-script references ([#250](https://github.com/dryvist/ansible-splunk/issues/250)) ([24000b9](https://github.com/dryvist/ansible-splunk/commit/24000b96aeb2a6d34f12b6ba27ad12bd4f067c2d))
* **inventory:** repoint containers['object-storage'] lookups to renamed key 's3' ([#317](https://github.com/dryvist/ansible-splunk/issues/317)) ([d277c06](https://github.com/dryvist/ansible-splunk/commit/d277c06d573caea119ddb93d009eb0936c6610f3))
* **inventory:** stop restating the Splunk VM hostname outside deployment.json ([#418](https://github.com/dryvist/ansible-splunk/issues/418)) ([67895b1](https://github.com/dryvist/ansible-splunk/commit/67895b13c4cc1fa11729bf3edad0edca085066d4))
* make Molecule idempotence check deterministic ([#55](https://github.com/dryvist/ansible-splunk/issues/55)) ([b8b9741](https://github.com/dryvist/ansible-splunk/commit/b8b97413bf35934d6256ebc7e8d6e55dfcaf08aa))
* make Splunk Docker deployment idempotent and enable SSL ([f50eef3](https://github.com/dryvist/ansible-splunk/commit/f50eef3f3dbb539038ca9339ca20a2ce8cef12fe))
* migrate release-please config to packages format ([4090064](https://github.com/dryvist/ansible-splunk/commit/4090064b5895eafd967198f7979c9ec33be3d37a))
* **ntp:** scope remote_tmp to chrony validate so site.yml deploys ([#274](https://github.com/dryvist/ansible-splunk/issues/274)) ([3196e35](https://github.com/dryvist/ansible-splunk/commit/3196e35a25ba8a9c2d0a53755080febddfcb3b65))
* pin ansible-core&gt;=2.16,&lt;2.18 for compatibility ([d4f90a9](https://github.com/dryvist/ansible-splunk/commit/d4f90a933c3c361bbcb3f9f39ce136b13099658c))
* pin Docker SDK versions for Molecule CI compatibility ([897b5d4](https://github.com/dryvist/ansible-splunk/commit/897b5d4e2fa506197b6321a88d4fe4348312e393))
* **playbooks:** align Splunk guest network with tofu inventory via guest agent ([#295](https://github.com/dryvist/ansible-splunk/issues/295)) ([5307125](https://github.com/dryvist/ansible-splunk/commit/5307125306623250b86b151eeb97093bb83f8477))
* **playbooks:** stop play vars_files clobbering group_vars overrides ([#312](https://github.com/dryvist/ansible-splunk/issues/312)) ([4ec0cd8](https://github.com/dryvist/ansible-splunk/commit/4ec0cd8e7a370126496ac6937921196c2aa878dd))
* point callers at renamed cc- reusable workflows ([5b9dd70](https://github.com/dryvist/ansible-splunk/commit/5b9dd701c01487e300138fac3ee813a7cfde9f6e))
* **pre-commit:** exclude release-please CHANGELOG.md from markdownlint ([#220](https://github.com/dryvist/ansible-splunk/issues/220)) ([a40f964](https://github.com/dryvist/ansible-splunk/commit/a40f964d37be6a9e306f05a6b22363981ce8f695))
* **release-please:** inherit dryvist/.github org-native caller ([#237](https://github.com/dryvist/ansible-splunk/issues/237)) ([06a70e0](https://github.com/dryvist/ansible-splunk/commit/06a70e06904725f721a1b68ed8b173d08e3c4796))
* remove claude-review workflow ([#114](https://github.com/dryvist/ansible-splunk/issues/114)) ([9d6f157](https://github.com/dryvist/ansible-splunk/commit/9d6f157b4f6c9afd8d3ea19dcf46a52e8fce577b))
* remove Python 3.9, use syntax-only molecule test ([294357a](https://github.com/dryvist/ansible-splunk/commit/294357a871870ad7217f33fdfadd88558978b4e5))
* remove quotes from inputs.conf values and add post-restart health check ([#34](https://github.com/dryvist/ansible-splunk/issues/34)) ([65c3fd3](https://github.com/dryvist/ansible-splunk/commit/65c3fd374cc7a3fa50a8f7ba7995d6a578682e9b))
* repoint retired-repo references to live canonical repos ([#239](https://github.com/dryvist/ansible-splunk/issues/239)) ([96f6a9f](https://github.com/dryvist/ansible-splunk/commit/96f6a9f16d9bc01d23732e7f9b9902ca84bf27f8))
* restructure CLAUDE.md from wiki to rulebook ([#120](https://github.com/dryvist/ansible-splunk/issues/120)) ([09c4b5b](https://github.com/dryvist/ansible-splunk/commit/09c4b5b3312f6fc4202b29a7134cc9f29e911f80))
* **runner:** keep OpenBao token out of argv ([866d811](https://github.com/dryvist/ansible-splunk/commit/866d811a78eb5ff55e8cccbd2fc34a2fc8327d33))
* **runner:** pass OpenBao token to Ansible ([a742638](https://github.com/dryvist/ansible-splunk/commit/a74263889321c0e733587ab393aff41b0fb8a9b9))
* set ANSIBLE_COLLECTIONS_PATH for molecule tests ([d6a9288](https://github.com/dryvist/ansible-splunk/commit/d6a9288fb50f4b4c6167cf4a20dd7582a928587e))
* **splunk_docker:** add openbao voter-health silence detector ([#445](https://github.com/dryvist/ansible-splunk/issues/445)) ([f6c2927](https://github.com/dryvist/ansible-splunk/commit/f6c2927ad9d0e50137b2a94be079ac7a3b6c571b))
* **splunk_docker:** alarm on index-volume headroom and freeze failures ([#412](https://github.com/dryvist/ansible-splunk/issues/412)) ([e594f78](https://github.com/dryvist/ansible-splunk/commit/e594f78f287b749c97d93590bf197edf4020ce29))
* **splunk_docker:** assert the MCP 202 patch actually landed ([#414](https://github.com/dryvist/ansible-splunk/issues/414)) ([0821479](https://github.com/dryvist/ansible-splunk/commit/0821479be0abbf23ddbb87b2929122fd6d0b1a20))
* **splunk_docker:** bring Splunk's own indexes inside the volume cap ([#440](https://github.com/dryvist/ansible-splunk/issues/440)) ([6adf9e3](https://github.com/dryvist/ansible-splunk/commit/6adf9e3af1caa48b41a1ff7ffa22a22b04e8cb25))
* **splunk_docker:** cap firewall and unifi by size for a week of headroom ([#401](https://github.com/dryvist/ansible-splunk/issues/401)) ([992a38e](https://github.com/dryvist/ansible-splunk/commit/992a38eea0daff2eb85e4abf86cbf2e2909c8dd1))
* **splunk_docker:** create host splunk user/group matching container UID ([#182](https://github.com/dryvist/ansible-splunk/issues/182)) ([446056d](https://github.com/dryvist/ansible-splunk/commit/446056de2fe85387b338b8b799f1813a29e408dc))
* **splunk_docker:** cut unifi retention to 90d to reclaim disk ([#399](https://github.com/dryvist/ansible-splunk/issues/399)) ([72a97e2](https://github.com/dryvist/ansible-splunk/commit/72a97e2be311d1ab56880e3523fa2fbc65e99e26))
* **splunk_docker:** deploy alerts to an app namespace so they dispatch ([#455](https://github.com/dryvist/ansible-splunk/issues/455)) ([aef95f8](https://github.com/dryvist/ansible-splunk/commit/aef95f8deb7f6f658ffe5542709555163399e6b1))
* **splunk_docker:** derive silence-detector lookback and threshold, not a flat constant ([#457](https://github.com/dryvist/ansible-splunk/issues/457)) ([446bc2a](https://github.com/dryvist/ansible-splunk/commit/446bc2a968376d4022fc6e2c7833aa15709c8d95))
* **splunk_docker:** fall back to a config file for frozen-archive creds ([#403](https://github.com/dryvist/ansible-splunk/issues/403)) ([75950fa](https://github.com/dryvist/ansible-splunk/commit/75950faf492d314129b9afe2a3408bfa535ecc04))
* **splunk_docker:** guard tstats zero-row blind spot in silence detectors ([#460](https://github.com/dryvist/ansible-splunk/issues/460)) ([389dbcc](https://github.com/dryvist/ansible-splunk/commit/389dbcc8a0d445f7e90ba5133f344d6e2daab1a0))
* **splunk_docker:** install the extractor the archive unpack needs ([#437](https://github.com/dryvist/ansible-splunk/issues/437)) ([d167401](https://github.com/dryvist/ansible-splunk/commit/d167401cdf201675db11e227a6dfa23384292247))
* **splunk_docker:** make volume caps opt-in so the guard cannot block itself ([#388](https://github.com/dryvist/ansible-splunk/issues/388)) ([f2c068d](https://github.com/dryvist/ansible-splunk/commit/f2c068d75f9cad6b60eec267b0e5c2caa0c0bed5))
* **splunk_docker:** match grouped-stats BY keyword case-insensitively ([#465](https://github.com/dryvist/ansible-splunk/issues/465)) ([0e4034f](https://github.com/dryvist/ansible-splunk/commit/0e4034f4ed02a7fca2c2741cc696b0685e9ccf6e))
* **splunk_docker:** move frozen archive to a dedicated B2 bucket ([#405](https://github.com/dryvist/ansible-splunk/issues/405)) ([1fa0ead](https://github.com/dryvist/ansible-splunk/commit/1fa0ead8cb29c83d928ad2dcfa6eedbb79a55793))
* **splunk_docker:** order the archive before compose, and make dry runs work ([#393](https://github.com/dryvist/ansible-splunk/issues/393)) ([7a7d1c4](https://github.com/dryvist/ansible-splunk/commit/7a7d1c4ea3da8d813720695e065be84f451c0c55))
* **splunk_docker:** publish the Traefik-fronted MCP URL, not the raw mgmt endpoint ([#351](https://github.com/dryvist/ansible-splunk/issues/351)) ([ddbab68](https://github.com/dryvist/ansible-splunk/commit/ddbab6862f0d48c98bb272e95b285b2e3b74ebb9))
* **splunk_docker:** reclaim index-volume capacity hidden by fs reserve ([#381](https://github.com/dryvist/ansible-splunk/issues/381)) ([a5eab6e](https://github.com/dryvist/ansible-splunk/commit/a5eab6ecb870a032219a237b1d27482a40b22c95))
* **splunk_docker:** repoint router silence/spike detectors to index=os_ai ([#462](https://github.com/dryvist/ansible-splunk/issues/462)) ([bd7481e](https://github.com/dryvist/ansible-splunk/commit/bd7481e5e863e9b012067c98b67a4cd75e72d3c1))
* **splunk_docker:** retry transport failures in the freeze upload ([#396](https://github.com/dryvist/ansible-splunk/issues/396)) ([fd061a6](https://github.com/dryvist/ansible-splunk/commit/fd061a6c913f5db6e723c486113aebd2c6434fa1))
* **splunk_docker:** return HTTP 202 for notifications/initialized ([#335](https://github.com/dryvist/ansible-splunk/issues/335)) ([3a65d1a](https://github.com/dryvist/ansible-splunk/commit/3a65d1a4b1df3e414c3df9feceed31f71a091057))
* **splunk_docker:** shorten cold_to_frozen upload timeout to 60s ([#407](https://github.com/dryvist/ansible-splunk/issues/407)) ([bc0d5b3](https://github.com/dryvist/ansible-splunk/commit/bc0d5b3f13b56b547e70ac584feb54c5b75608dd))
* **splunk_docker:** stop the archive probing for a bucket it cannot create ([#441](https://github.com/dryvist/ansible-splunk/issues/441)) ([3a0b94c](https://github.com/dryvist/ansible-splunk/commit/3a0b94c0b0cd3db0d38bb734a33f25ba21e55ada))
* **splunk_docker:** stream frozen-bucket uploads and make restore usable ([#416](https://github.com/dryvist/ansible-splunk/issues/416)) ([e5c72cf](https://github.com/dryvist/ansible-splunk/commit/e5c72cf140e1bf230211a18dde982ccb0ddf9130))
* **splunk:** auto-reconcile admin password with SPLUNK_PASSWORD ([#282](https://github.com/dryvist/ansible-splunk/issues/282)) ([d3718b1](https://github.com/dryvist/ansible-splunk/commit/d3718b1eb039a10af1f4bc5db31c0a97bd2a5264))
* **splunkbase:** fail on a missing object-storage client, not on storage ([#429](https://github.com/dryvist/ansible-splunk/issues/429)) ([156b907](https://github.com/dryvist/ansible-splunk/commit/156b907e4ec400e20a6d5fae76870bdbbb5a7cce))
* **splunk:** drop the orphaned otel index ([#471](https://github.com/dryvist/ansible-splunk/issues/471)) ([b857df8](https://github.com/dryvist/ansible-splunk/commit/b857df81642d3dcc6597f884a8d5ada483f91bc4))
* **splunk:** keep OpenBao publishing controller-local ([d8a7c2a](https://github.com/dryvist/ansible-splunk/commit/d8a7c2a645d7c2ad260c0cf41e5d91c7c5f33170))
* **splunk:** mint MCP tokens via the app mcp_token endpoint (aud=mcp) ([#313](https://github.com/dryvist/ansible-splunk/issues/313)) ([4487d18](https://github.com/dryvist/ansible-splunk/commit/4487d183e6c69c78eb0e272c55dc5e225ddbd55a))
* **splunk:** rename metric index netmon -&gt; netmon_metrics ([#269](https://github.com/dryvist/ansible-splunk/issues/269)) ([1b110e0](https://github.com/dryvist/ansible-splunk/commit/1b110e0c4764b4d8dd7bf2e3b7bef2cef6d82859))
* **splunk:** repoint Splunkbase sync MinIO → object-storage (RustFS) ([#276](https://github.com/dryvist/ansible-splunk/issues/276)) ([b318baa](https://github.com/dryvist/ansible-splunk/commit/b318baa86045852065eade5c9bb823ad0d6616a0))
* **splunk:** restore the freshness report's search, welded away by a comment ([#477](https://github.com/dryvist/ansible-splunk/issues/477)) ([a28e380](https://github.com/dryvist/ansible-splunk/commit/a28e3807ba8a457bd129476bb987d4f152d7a39b))
* **splunk:** rotate managed MCP token safely ([#366](https://github.com/dryvist/ansible-splunk/issues/366)) ([6296b4a](https://github.com/dryvist/ansible-splunk/commit/6296b4a6ae8e61cc78b393ac342b25b9a222cc72))
* **splunk:** secure OpenBao-backed token publication ([93b0cb4](https://github.com/dryvist/ansible-splunk/commit/93b0cb4680ef21a98e1da013ce42a6d2a8af3f90))
* **splunk:** size the frozen-upload timeout as a stall detector ([#426](https://github.com/dryvist/ansible-splunk/issues/426)) ([bc9653c](https://github.com/dryvist/ansible-splunk/commit/bc9653c8ec8cd8a9a705f1f021fd94576575a5aa))
* **splunk:** validate MCP tokens the way Splunk actually issues them ([#434](https://github.com/dryvist/ansible-splunk/issues/434)) ([66d8ac9](https://github.com/dryvist/ansible-splunk/commit/66d8ac9f42b19628c791639e4746fcd916e22bf9))
* support Python 3.9 and fix Docker-in-Docker storage ([0bed704](https://github.com/dryvist/ansible-splunk/commit/0bed7047e788dfd7a55a7b03f4b2cfb426f89b3b))
* update CI badge links to point to ci-gate.yml ([#166](https://github.com/dryvist/ansible-splunk/issues/166)) ([6645415](https://github.com/dryvist/ansible-splunk/commit/6645415a96fab58b366f1463ee33d38fc1c8801f))
* update SSH configuration and inventory for Splunk VM ([2ac5dde](https://github.com/dryvist/ansible-splunk/commit/2ac5ddea3f34d3ceb0fde1aaedc41b503dc389c2))
* update stale nix-config references to nix-ai ([#105](https://github.com/dryvist/ansible-splunk/issues/105)) ([a657710](https://github.com/dryvist/ansible-splunk/commit/a657710ca9d6589333be699bf32a11b3919c1e1f))
* use ansible_facts dict to avoid INJECT_FACTS_AS_VARS deprecation ([#33](https://github.com/dryvist/ansible-splunk/issues/33)) ([b3f3bb0](https://github.com/dryvist/ansible-splunk/commit/b3f3bb06b232c4cea1b3edddd5199683096abbfa))
* use flexible community.docker version and verify collections ([1d3bbe1](https://github.com/dryvist/ansible-splunk/commit/1d3bbe1e19774bb58fb010af8d2957cc8c0e0952))
* use include_role in post_tasks so role defaults are available ([#35](https://github.com/dryvist/ansible-splunk/issues/35)) ([09c79ec](https://github.com/dryvist/ansible-splunk/commit/09c79ec2a12040b972111398c902c6f8f0a7c5b5))
* use nix-devenv ansible-apps shell instead of local flake.nix ([#110](https://github.com/dryvist/ansible-splunk/issues/110)) ([d18a3ca](https://github.com/dryvist/ansible-splunk/commit/d18a3ca7e65f6fa028e3f36413ecba376b607323))
* use packages attr, add doppler, gitignore .direnv ([#78](https://github.com/dryvist/ansible-splunk/issues/78)) ([2a05c4f](https://github.com/dryvist/ansible-splunk/commit/2a05c4f0f8bf50281e9c2e9bb13774bebb7bea1c))
* use role-prefixed variable names for ansible-lint compliance ([d1f9887](https://github.com/dryvist/ansible-splunk/commit/d1f98872f710e78372935ca7e2c36e4a5c23cbc0))
* use selectattr 'defined' test for github_repo filter ([#101](https://github.com/dryvist/ansible-splunk/issues/101)) ([409cdea](https://github.com/dryvist/ansible-splunk/commit/409cdeae623b2f2d7789289c98d3bc89c60435ca))


### Performance

* **ci:** cut Molecule runtime from ~30min to ~8min ([#56](https://github.com/dryvist/ansible-splunk/issues/56)) ([ef179a4](https://github.com/dryvist/ansible-splunk/commit/ef179a40513e328f3feb59cfb3d18e9f80a2901a))


### Refactoring

* **sync-splunkbase:** use the AWS CLI for object storage ([#438](https://github.com/dryvist/ansible-splunk/issues/438)) ([e82faa2](https://github.com/dryvist/ansible-splunk/commit/e82faa294a99665116167509e5843af00b2f7a94))

## [0.60.0](https://github.com/dryvist/ansible-splunk/compare/v0.59.0...v0.60.0) (2026-08-07)


### Features

* **splunk:** stage the otel_traces silence detector off the cutover gate ([#472](https://github.com/dryvist/ansible-splunk/issues/472)) ([456753a](https://github.com/dryvist/ansible-splunk/commit/456753a8da1ba4ee96b91ce1659930942ac30a6b))

## [0.59.0](https://github.com/dryvist/ansible-splunk/compare/v0.58.0...v0.59.0) (2026-08-07)


### Features

* **splunk_docker:** tag the alerting tasks so a converge can scope to them ([#470](https://github.com/dryvist/ansible-splunk/issues/470)) ([dabfa0e](https://github.com/dryvist/ansible-splunk/commit/dabfa0eabc6ba8949ecd7f4383664062e1703ee7))

## [0.58.0](https://github.com/dryvist/ansible-splunk/compare/v0.57.0...v0.58.0) (2026-08-07)


### Features

* **splunk_docker:** dedicated index per AI Docker service (7 new indexes) ([#473](https://github.com/dryvist/ansible-splunk/issues/473)) ([d327353](https://github.com/dryvist/ansible-splunk/commit/d3273537256875b5cf4991e79a037b896385f8c1))

## [0.57.0](https://github.com/dryvist/ansible-splunk/compare/v0.56.0...v0.57.0) (2026-08-05)


### Features

* **splunk_docker:** add LLM surface silence detectors and a freshness report ([#468](https://github.com/dryvist/ansible-splunk/issues/468)) ([857ed47](https://github.com/dryvist/ansible-splunk/commit/857ed471bfe3e33599b0c418d8451293f035c880))

## [0.56.0](https://github.com/dryvist/ansible-splunk/compare/v0.55.5...v0.56.0) (2026-08-04)


### Features

* **splunk:** create the ansible index and deploy pipeline-staleness alerts ([#456](https://github.com/dryvist/ansible-splunk/issues/456)) ([f88eac1](https://github.com/dryvist/ansible-splunk/commit/f88eac1251fb0fb90c17d973f6c6caa292be805a))

## [0.55.5](https://github.com/dryvist/ansible-splunk/compare/v0.55.4...v0.55.5) (2026-08-04)


### Bug Fixes

* **splunk_docker:** match grouped-stats BY keyword case-insensitively ([#465](https://github.com/dryvist/ansible-splunk/issues/465)) ([0e4034f](https://github.com/dryvist/ansible-splunk/commit/0e4034f4ed02a7fca2c2741cc696b0685e9ccf6e))

## [0.55.4](https://github.com/dryvist/ansible-splunk/compare/v0.55.3...v0.55.4) (2026-08-04)


### Bug Fixes

* **splunk_docker:** repoint router silence/spike detectors to index=os_ai ([#462](https://github.com/dryvist/ansible-splunk/issues/462)) ([bd7481e](https://github.com/dryvist/ansible-splunk/commit/bd7481e5e863e9b012067c98b67a4cd75e72d3c1))

## [0.55.3](https://github.com/dryvist/ansible-splunk/compare/v0.55.2...v0.55.3) (2026-08-04)


### Bug Fixes

* **splunk_docker:** guard tstats zero-row blind spot in silence detectors ([#460](https://github.com/dryvist/ansible-splunk/issues/460)) ([389dbcc](https://github.com/dryvist/ansible-splunk/commit/389dbcc8a0d445f7e90ba5133f344d6e2daab1a0))

## [0.55.2](https://github.com/dryvist/ansible-splunk/compare/v0.55.1...v0.55.2) (2026-08-04)


### Bug Fixes

* **splunk_docker:** derive silence-detector lookback and threshold, not a flat constant ([#457](https://github.com/dryvist/ansible-splunk/issues/457)) ([446bc2a](https://github.com/dryvist/ansible-splunk/commit/446bc2a968376d4022fc6e2c7833aa15709c8d95))

## [0.55.1](https://github.com/dryvist/ansible-splunk/compare/v0.55.0...v0.55.1) (2026-08-04)


### Bug Fixes

* **splunk_docker:** deploy alerts to an app namespace so they dispatch ([#455](https://github.com/dryvist/ansible-splunk/issues/455)) ([aef95f8](https://github.com/dryvist/ansible-splunk/commit/aef95f8deb7f6f658ffe5542709555163399e6b1))

## [0.55.0](https://github.com/dryvist/ansible-splunk/compare/v0.54.1...v0.55.0) (2026-08-04)


### Features

* **splunk:** alert on raw sector-counter movement, not just standing counts ([#453](https://github.com/dryvist/ansible-splunk/issues/453)) ([0f1bc4d](https://github.com/dryvist/ansible-splunk/commit/0f1bc4dbb58a52cb8ded73480c68bf2d19318f06))

## [0.54.1](https://github.com/dryvist/ansible-splunk/compare/v0.54.0...v0.54.1) (2026-08-02)


### Bug Fixes

* **ci:** drop unused id-token: write from ci-fix.yml ([#450](https://github.com/dryvist/ansible-splunk/issues/450)) ([ae3a270](https://github.com/dryvist/ansible-splunk/commit/ae3a270655414a4d0e5076fa7805f247d5364b9d))

## [0.54.0](https://github.com/dryvist/ansible-splunk/compare/v0.53.2...v0.54.0) (2026-08-02)


### Features

* **splunk:** add workstation index ([#448](https://github.com/dryvist/ansible-splunk/issues/448)) ([50017b8](https://github.com/dryvist/ansible-splunk/commit/50017b88ccf8667339188ea8581a899bdd120463))


### Bug Fixes

* **splunk_docker:** add openbao voter-health silence detector ([#445](https://github.com/dryvist/ansible-splunk/issues/445)) ([f6c2927](https://github.com/dryvist/ansible-splunk/commit/f6c2927ad9d0e50137b2a94be079ac7a3b6c571b))

## [0.53.2](https://github.com/dryvist/ansible-splunk/compare/v0.53.1...v0.53.2) (2026-07-31)


### Bug Fixes

* **splunk_docker:** stop the archive probing for a bucket it cannot create ([#441](https://github.com/dryvist/ansible-splunk/issues/441)) ([3a0b94c](https://github.com/dryvist/ansible-splunk/commit/3a0b94c0b0cd3db0d38bb734a33f25ba21e55ada))

## [0.53.1](https://github.com/dryvist/ansible-splunk/compare/v0.53.0...v0.53.1) (2026-07-31)


### Bug Fixes

* **splunk_docker:** bring Splunk's own indexes inside the volume cap ([#440](https://github.com/dryvist/ansible-splunk/issues/440)) ([6adf9e3](https://github.com/dryvist/ansible-splunk/commit/6adf9e3af1caa48b41a1ff7ffa22a22b04e8cb25))

## [0.53.0](https://github.com/dryvist/ansible-splunk/compare/v0.52.2...v0.53.0) (2026-07-31)


### ⚠ BREAKING CHANGES

* **sync-splunkbase:** the controller now needs `aws` on PATH instead of the previous object-storage client.

### Refactoring

* **sync-splunkbase:** use the AWS CLI for object storage ([#438](https://github.com/dryvist/ansible-splunk/issues/438)) ([e82faa2](https://github.com/dryvist/ansible-splunk/commit/e82faa294a99665116167509e5843af00b2f7a94))

## [0.52.2](https://github.com/dryvist/ansible-splunk/compare/v0.52.1...v0.52.2) (2026-07-31)


### Bug Fixes

* **splunk_docker:** install the extractor the archive unpack needs ([#437](https://github.com/dryvist/ansible-splunk/issues/437)) ([d167401](https://github.com/dryvist/ansible-splunk/commit/d167401cdf201675db11e227a6dfa23384292247))

## [0.52.1](https://github.com/dryvist/ansible-splunk/compare/v0.52.0...v0.52.1) (2026-07-31)


### Bug Fixes

* **splunk:** validate MCP tokens the way Splunk actually issues them ([#434](https://github.com/dryvist/ansible-splunk/issues/434)) ([66d8ac9](https://github.com/dryvist/ansible-splunk/commit/66d8ac9f42b19628c791639e4746fcd916e22bf9))

## [0.52.0](https://github.com/dryvist/ansible-splunk/compare/v0.51.3...v0.52.0) (2026-07-31)


### Features

* **splunk:** cap the index volumes now the archive is proven ([#430](https://github.com/dryvist/ansible-splunk/issues/430)) ([7f9b513](https://github.com/dryvist/ansible-splunk/commit/7f9b513cfb48ef873a2a90cc3139fb310a719602))


### Bug Fixes

* **splunkbase:** fail on a missing object-storage client, not on storage ([#429](https://github.com/dryvist/ansible-splunk/issues/429)) ([156b907](https://github.com/dryvist/ansible-splunk/commit/156b907e4ec400e20a6d5fae76870bdbbb5a7cce))

## [0.51.3](https://github.com/dryvist/ansible-splunk/compare/v0.51.2...v0.51.3) (2026-07-31)


### Bug Fixes

* **ci:** install both requirements sections in the syntax-check job ([#427](https://github.com/dryvist/ansible-splunk/issues/427)) ([3c592da](https://github.com/dryvist/ansible-splunk/commit/3c592dab9da1811c66d7a31dafc80d02250fec96))

## [0.51.2](https://github.com/dryvist/ansible-splunk/compare/v0.51.1...v0.51.2) (2026-07-31)


### Bug Fixes

* **splunk:** size the frozen-upload timeout as a stall detector ([#426](https://github.com/dryvist/ansible-splunk/issues/426)) ([bc9653c](https://github.com/dryvist/ansible-splunk/commit/bc9653c8ec8cd8a9a705f1f021fd94576575a5aa))

## [0.51.1](https://github.com/dryvist/ansible-splunk/compare/v0.51.0...v0.51.1) (2026-07-31)


### Bug Fixes

* **deps:** install both requirements sections, and ignore what they fetch ([#420](https://github.com/dryvist/ansible-splunk/issues/420)) ([6eaaff4](https://github.com/dryvist/ansible-splunk/commit/6eaaff40a9467c74cb946af6db9c3ba335380062))

## [0.51.0](https://github.com/dryvist/ansible-splunk/compare/v0.50.0...v0.51.0) (2026-07-31)


### Features

* **splunk_docker:** raise firewall and unifi index caps to round values ([#417](https://github.com/dryvist/ansible-splunk/issues/417)) ([7cc2595](https://github.com/dryvist/ansible-splunk/commit/7cc2595cf8d4dd7741e188d26f11a3029bad4af5))


### Bug Fixes

* **splunk_docker:** stream frozen-bucket uploads and make restore usable ([#416](https://github.com/dryvist/ansible-splunk/issues/416)) ([e5c72cf](https://github.com/dryvist/ansible-splunk/commit/e5c72cf140e1bf230211a18dde982ccb0ddf9130))

## [0.50.0](https://github.com/dryvist/ansible-splunk/compare/v0.49.10...v0.50.0) (2026-07-31)


### Features

* **splunk:** archive Splunkbase release history ([#422](https://github.com/dryvist/ansible-splunk/issues/422)) ([9d6fec3](https://github.com/dryvist/ansible-splunk/commit/9d6fec30377b40a0b5cb363d4c770d1cfbf43f24))

## [Unreleased]

### Added

* Archive every exposed Splunkbase release under an immutable RustFS key with a SHA-256 catalog, while keeping archive-only references out of the Splunk VM manifest.

## [0.49.10](https://github.com/dryvist/ansible-splunk/compare/v0.49.9...v0.49.10) (2026-07-31)


### Bug Fixes

* **inventory:** stop restating the Splunk VM hostname outside deployment.json ([#418](https://github.com/dryvist/ansible-splunk/issues/418)) ([67895b1](https://github.com/dryvist/ansible-splunk/commit/67895b13c4cc1fa11729bf3edad0edca085066d4))

## [0.49.9](https://github.com/dryvist/ansible-splunk/compare/v0.49.8...v0.49.9) (2026-07-29)


### Bug Fixes

* **splunk_docker:** assert the MCP 202 patch actually landed ([#414](https://github.com/dryvist/ansible-splunk/issues/414)) ([0821479](https://github.com/dryvist/ansible-splunk/commit/0821479be0abbf23ddbb87b2929122fd6d0b1a20))

## [0.49.8](https://github.com/dryvist/ansible-splunk/compare/v0.49.7...v0.49.8) (2026-07-27)


### Bug Fixes

* **splunk_docker:** alarm on index-volume headroom and freeze failures ([#412](https://github.com/dryvist/ansible-splunk/issues/412)) ([e594f78](https://github.com/dryvist/ansible-splunk/commit/e594f78f287b749c97d93590bf197edf4020ce29))

## [0.49.7](https://github.com/dryvist/ansible-splunk/compare/v0.49.6...v0.49.7) (2026-07-27)


### Bug Fixes

* **splunk_docker:** shorten cold_to_frozen upload timeout to 60s ([#407](https://github.com/dryvist/ansible-splunk/issues/407)) ([bc0d5b3](https://github.com/dryvist/ansible-splunk/commit/bc0d5b3f13b56b547e70ac584feb54c5b75608dd))

## [0.49.6](https://github.com/dryvist/ansible-splunk/compare/v0.49.5...v0.49.6) (2026-07-26)


### Bug Fixes

* **splunk_docker:** move frozen archive to a dedicated B2 bucket ([#405](https://github.com/dryvist/ansible-splunk/issues/405)) ([1fa0ead](https://github.com/dryvist/ansible-splunk/commit/1fa0ead8cb29c83d928ad2dcfa6eedbb79a55793))

## [0.49.5](https://github.com/dryvist/ansible-splunk/compare/v0.49.4...v0.49.5) (2026-07-26)


### Bug Fixes

* **splunk_docker:** fall back to a config file for frozen-archive creds ([#403](https://github.com/dryvist/ansible-splunk/issues/403)) ([75950fa](https://github.com/dryvist/ansible-splunk/commit/75950faf492d314129b9afe2a3408bfa535ecc04))

## [0.49.4](https://github.com/dryvist/ansible-splunk/compare/v0.49.3...v0.49.4) (2026-07-26)


### Bug Fixes

* **splunk_docker:** cap firewall and unifi by size for a week of headroom ([#401](https://github.com/dryvist/ansible-splunk/issues/401)) ([992a38e](https://github.com/dryvist/ansible-splunk/commit/992a38eea0daff2eb85e4abf86cbf2e2909c8dd1))

## [0.49.3](https://github.com/dryvist/ansible-splunk/compare/v0.49.2...v0.49.3) (2026-07-26)


### Bug Fixes

* **splunk_docker:** cut unifi retention to 90d to reclaim disk ([#399](https://github.com/dryvist/ansible-splunk/issues/399)) ([72a97e2](https://github.com/dryvist/ansible-splunk/commit/72a97e2be311d1ab56880e3523fa2fbc65e99e26))

## [0.49.2](https://github.com/dryvist/ansible-splunk/compare/v0.49.1...v0.49.2) (2026-07-26)


### Bug Fixes

* **splunk_docker:** retry transport failures in the freeze upload ([#396](https://github.com/dryvist/ansible-splunk/issues/396)) ([fd061a6](https://github.com/dryvist/ansible-splunk/commit/fd061a6c913f5db6e723c486113aebd2c6434fa1))

## [0.49.1](https://github.com/dryvist/ansible-splunk/compare/v0.49.0...v0.49.1) (2026-07-26)


### Bug Fixes

* **splunk_docker:** order the archive before compose, and make dry runs work ([#393](https://github.com/dryvist/ansible-splunk/issues/393)) ([7a7d1c4](https://github.com/dryvist/ansible-splunk/commit/7a7d1c4ea3da8d813720695e065be84f451c0c55))

## [0.49.0](https://github.com/dryvist/ansible-splunk/compare/v0.48.0...v0.49.0) (2026-07-26)


### Features

* **splunk_docker:** add os_proxmox and os_ai to decompose the os catch-all ([#390](https://github.com/dryvist/ansible-splunk/issues/390)) ([c3e28a2](https://github.com/dryvist/ansible-splunk/commit/c3e28a2ac338e656f72900cb4c6771311f75c8aa))

## [0.48.0](https://github.com/dryvist/ansible-splunk/compare/v0.47.1...v0.48.0) (2026-07-26)


### Features

* **splunk:** enable the frozen-bucket archive ([#391](https://github.com/dryvist/ansible-splunk/issues/391)) ([381acec](https://github.com/dryvist/ansible-splunk/commit/381acecff58833ff14a1e851745d011f7d99dd5b))

## [0.47.1](https://github.com/dryvist/ansible-splunk/compare/v0.47.0...v0.47.1) (2026-07-26)


### Bug Fixes

* **splunk_docker:** make volume caps opt-in so the guard cannot block itself ([#388](https://github.com/dryvist/ansible-splunk/issues/388)) ([f2c068d](https://github.com/dryvist/ansible-splunk/commit/f2c068d75f9cad6b60eec267b0e5c2caa0c0bed5))

## [0.47.0](https://github.com/dryvist/ansible-splunk/compare/v0.46.0...v0.47.0) (2026-07-26)


### Features

* **splunk_docker:** archive frozen buckets instead of deleting them ([#386](https://github.com/dryvist/ansible-splunk/issues/386)) ([7a1deca](https://github.com/dryvist/ansible-splunk/commit/7a1decaeb39bdc36c36941f7863b16f12ad032cd))

## [0.46.0](https://github.com/dryvist/ansible-splunk/compare/v0.45.1...v0.46.0) (2026-07-26)


### Features

* **splunk_docker:** hot_warm/cold volume tiering with a capacity preflight ([#384](https://github.com/dryvist/ansible-splunk/issues/384)) ([8eee970](https://github.com/dryvist/ansible-splunk/commit/8eee970f776bbe22777b2e62344d1ad0077a578f))

## [0.45.1](https://github.com/dryvist/ansible-splunk/compare/v0.45.0...v0.45.1) (2026-07-26)


### Bug Fixes

* **splunk_docker:** reclaim index-volume capacity hidden by fs reserve ([#381](https://github.com/dryvist/ansible-splunk/issues/381)) ([a5eab6e](https://github.com/dryvist/ansible-splunk/commit/a5eab6ecb870a032219a237b1d27482a40b22c95))

## [0.45.0](https://github.com/dryvist/ansible-splunk/compare/v0.44.0...v0.45.0) (2026-07-25)


### Features

* **splunk_docker:** add otel_traces index for OTLP trace spans ([#379](https://github.com/dryvist/ansible-splunk/issues/379)) ([4f8a618](https://github.com/dryvist/ansible-splunk/commit/4f8a61872606d9b0308b28f13cec1c09109fc8fa))

## [0.44.0](https://github.com/dryvist/ansible-splunk/compare/v0.43.0...v0.44.0) (2026-07-24)


### Features

* **cluster:** Splunk-native HA cluster topology and converge ([#376](https://github.com/dryvist/ansible-splunk/issues/376)) ([b33ef94](https://github.com/dryvist/ansible-splunk/commit/b33ef94eeef9d1d03870cb383b077169cc0667d2))

## [0.43.0](https://github.com/dryvist/ansible-splunk/compare/v0.42.2...v0.43.0) (2026-07-23)


### Features

* **splunk:** add hardware telemetry index + disk-failure alerts ([#374](https://github.com/dryvist/ansible-splunk/issues/374)) ([e88d206](https://github.com/dryvist/ansible-splunk/commit/e88d2066197de97b02e8859ea5db84d6cb2807ab))

## [0.42.2](https://github.com/dryvist/ansible-splunk/compare/v0.42.1...v0.42.2) (2026-07-22)


### Bug Fixes

* **runner:** keep OpenBao token out of argv ([866d811](https://github.com/dryvist/ansible-splunk/commit/866d811a78eb5ff55e8cccbd2fc34a2fc8327d33))
* **runner:** pass OpenBao token to Ansible ([a742638](https://github.com/dryvist/ansible-splunk/commit/a74263889321c0e733587ab393aff41b0fb8a9b9))
* **splunk:** keep OpenBao publishing controller-local ([d8a7c2a](https://github.com/dryvist/ansible-splunk/commit/d8a7c2a645d7c2ad260c0cf41e5d91c7c5f33170))
* **splunk:** secure OpenBao-backed token publication ([93b0cb4](https://github.com/dryvist/ansible-splunk/commit/93b0cb4680ef21a98e1da013ce42a6d2a8af3f90))

## [0.42.1](https://github.com/dryvist/ansible-splunk/compare/v0.42.0...v0.42.1) (2026-07-22)


### Bug Fixes

* **splunk:** rotate managed MCP token safely ([#366](https://github.com/dryvist/ansible-splunk/issues/366)) ([6296b4a](https://github.com/dryvist/ansible-splunk/commit/6296b4a6ae8e61cc78b393ac342b25b9a222cc72))

## [0.42.0](https://github.com/dryvist/ansible-splunk/compare/v0.41.0...v0.42.0) (2026-07-21)


### Features

* **splunk:** add os_metrics metric index for host OS telemetry ([#363](https://github.com/dryvist/ansible-splunk/issues/363)) ([a3b311d](https://github.com/dryvist/ansible-splunk/commit/a3b311df9c1abdcd65c2c1235c2221a00cc00862))

## [0.41.0](https://github.com/dryvist/ansible-splunk/compare/v0.40.0...v0.41.0) (2026-07-20)


### Features

* **splunk_docker:** add dedicated hermes index ([#357](https://github.com/dryvist/ansible-splunk/issues/357)) ([8baf82a](https://github.com/dryvist/ansible-splunk/commit/8baf82a03ad50167ba02ecbf281ab62912f0f4e5))

## [0.40.0](https://github.com/dryvist/ansible-splunk/compare/v0.39.1...v0.40.0) (2026-07-19)


### Features

* **splunk_docker:** Hermes delivery SLO alert (INC-17088) ([#355](https://github.com/dryvist/ansible-splunk/issues/355)) ([7c30d37](https://github.com/dryvist/ansible-splunk/commit/7c30d372fcf5cb7aa9a91730661a28c57d6d7f20))

## [0.39.1](https://github.com/dryvist/ansible-splunk/compare/v0.39.0...v0.39.1) (2026-07-18)


### Bug Fixes

* **splunk_docker:** publish the Traefik-fronted MCP URL, not the raw mgmt endpoint ([#351](https://github.com/dryvist/ansible-splunk/issues/351)) ([ddbab68](https://github.com/dryvist/ansible-splunk/commit/ddbab6862f0d48c98bb272e95b285b2e3b74ebb9))

## [0.39.0](https://github.com/dryvist/ansible-splunk/compare/v0.38.0...v0.39.0) (2026-07-16)


### Features

* **scripts:** mint short-lived SSH certificates from the OpenBao CA in run-ansible.sh ([#349](https://github.com/dryvist/ansible-splunk/issues/349)) ([6a40a0a](https://github.com/dryvist/ansible-splunk/commit/6a40a0a912fe1abbcff8cc4c62a9ac850e7bec06))

## [0.38.0](https://github.com/dryvist/ansible-splunk/compare/v0.37.0...v0.38.0) (2026-07-16)


### Features

* **splunk:** enable Splunk MCP token publish to OpenBao ([#345](https://github.com/dryvist/ansible-splunk/issues/345)) ([9850503](https://github.com/dryvist/ansible-splunk/commit/9850503b7d5d0473d44405227dae92b353ba02ff))

## [0.37.0](https://github.com/dryvist/ansible-splunk/compare/v0.36.0...v0.37.0) (2026-07-16)


### Features

* **alerts:** ntfy + Slack delivery, repoint LLM router alerts at live data ([#342](https://github.com/dryvist/ansible-splunk/issues/342)) ([0f10cbb](https://github.com/dryvist/ansible-splunk/commit/0f10cbb784a882fd43709bdca4365f1c61acfbd5))

## [0.36.0](https://github.com/dryvist/ansible-splunk/compare/v0.35.0...v0.36.0) (2026-07-16)


### Features

* **splunk:** publish MCP credentials to OpenBao ([#341](https://github.com/dryvist/ansible-splunk/issues/341)) ([2550bbc](https://github.com/dryvist/ansible-splunk/commit/2550bbcd18e5e4ace7ce8f74a398b0f579f8e9ce))

## [0.35.0](https://github.com/dryvist/ansible-splunk/compare/v0.34.1...v0.35.0) (2026-07-13)


### Features

* use shared OpenBao inventory resolver ([#339](https://github.com/dryvist/ansible-splunk/issues/339)) ([90f54e5](https://github.com/dryvist/ansible-splunk/commit/90f54e52f3ca586822f7efe509a1d0c516430104))

## [0.34.1](https://github.com/dryvist/ansible-splunk/compare/v0.34.0...v0.34.1) (2026-07-10)


### Bug Fixes

* **splunk_docker:** return HTTP 202 for notifications/initialized ([#335](https://github.com/dryvist/ansible-splunk/issues/335)) ([3a65d1a](https://github.com/dryvist/ansible-splunk/commit/3a65d1a4b1df3e414c3df9feceed31f71a091057))

## [0.34.0](https://github.com/dryvist/ansible-splunk/compare/v0.33.0...v0.34.0) (2026-07-10)


### Features

* **splunk:** bench verdict-maturity + score-trend reports from mlx:bench feed ([#333](https://github.com/dryvist/ansible-splunk/issues/333)) ([23a3069](https://github.com/dryvist/ansible-splunk/commit/23a306977b152795f5ebcdf3aa1a58cb27d32a7a))

## [0.33.0](https://github.com/dryvist/ansible-splunk/compare/v0.32.0...v0.33.0) (2026-07-10)


### Features

* **splunk:** add TA Studio splunkbase app ([#331](https://github.com/dryvist/ansible-splunk/issues/331)) ([891ddae](https://github.com/dryvist/ansible-splunk/commit/891ddaebab78b26011fb0c92a634ac9e90dd5294))

## [0.32.0](https://github.com/dryvist/ansible-splunk/compare/v0.31.0...v0.32.0) (2026-07-10)


### Features

* **splunk:** night-cluster rank-error + idle-cluster saved searches ([5fedef0](https://github.com/dryvist/ansible-splunk/commit/5fedef0015664e8f9012209dab8efaaba46a4fd8))

## [0.31.0](https://github.com/dryvist/ansible-splunk/compare/v0.30.0...v0.31.0) (2026-07-10)


### Features

* **splunk:** add Traefik Splunkbase app ([#324](https://github.com/dryvist/ansible-splunk/issues/324)) ([df3ee3b](https://github.com/dryvist/ansible-splunk/commit/df3ee3bcb2a8a74a19b9530831a6c7f77ae8eb55))

## [0.30.0](https://github.com/dryvist/ansible-splunk/compare/v0.29.3...v0.30.0) (2026-07-09)


### Features

* **splunk:** serving memory-headroom + Metal ceiling alerts ([#326](https://github.com/dryvist/ansible-splunk/issues/326)) ([bafb66e](https://github.com/dryvist/ansible-splunk/commit/bafb66eae47feae5ea22d20f08ada9eb307874f4))

## [0.29.3](https://github.com/dryvist/ansible-splunk/compare/v0.29.2...v0.29.3) (2026-07-08)


### Bug Fixes

* **inventory:** repoint containers['object-storage'] lookups to renamed key 's3' ([#317](https://github.com/dryvist/ansible-splunk/issues/317)) ([d277c06](https://github.com/dryvist/ansible-splunk/commit/d277c06d573caea119ddb93d009eb0936c6610f3))

## [0.29.2](https://github.com/dryvist/ansible-splunk/compare/v0.29.1...v0.29.2) (2026-07-08)


### Bug Fixes

* **playbooks:** stop play vars_files clobbering group_vars overrides ([#312](https://github.com/dryvist/ansible-splunk/issues/312)) ([4ec0cd8](https://github.com/dryvist/ansible-splunk/commit/4ec0cd8e7a370126496ac6937921196c2aa878dd))

## [0.29.1](https://github.com/dryvist/ansible-splunk/compare/v0.29.0...v0.29.1) (2026-07-08)


### Bug Fixes

* **splunk:** mint MCP tokens via the app mcp_token endpoint (aud=mcp) ([#313](https://github.com/dryvist/ansible-splunk/issues/313)) ([4487d18](https://github.com/dryvist/ansible-splunk/commit/4487d183e6c69c78eb0e272c55dc5e225ddbd55a))

## [0.29.0](https://github.com/dryvist/ansible-splunk/compare/v0.28.1...v0.29.0) (2026-07-08)


### Features

* **splunk:** mint per-user auth tokens for MCP service accounts ([#309](https://github.com/dryvist/ansible-splunk/issues/309)) ([74f68cb](https://github.com/dryvist/ansible-splunk/commit/74f68cb35ed1856a9808fbd467397388fa7a4d69))

## [0.28.1](https://github.com/dryvist/ansible-splunk/compare/v0.28.0...v0.28.1) (2026-07-07)


### Bug Fixes

* **apps:** fail-soft guest-side add-on installs so config handlers still flush ([#308](https://github.com/dryvist/ansible-splunk/issues/308)) ([5935a27](https://github.com/dryvist/ansible-splunk/commit/5935a27faf223576e2e9aee95f19f3eb13aa8955))

## [0.28.0](https://github.com/dryvist/ansible-splunk/compare/v0.27.0...v0.28.0) (2026-07-07)


### Features

* **alerts:** add data-driven per-index silence detectors ([#304](https://github.com/dryvist/ansible-splunk/issues/304)) ([1991880](https://github.com/dryvist/ansible-splunk/commit/199188037aba5ecc3a2edb5d835b68d4b052978e))

## [0.27.0](https://github.com/dryvist/ansible-splunk/compare/v0.26.0...v0.27.0) (2026-07-07)


### Features

* **hec:** allow per-token extra target indexes via extra_hec_indexes ([#302](https://github.com/dryvist/ansible-splunk/issues/302)) ([3193361](https://github.com/dryvist/ansible-splunk/commit/31933615be8556425e47c803df864aa4d884f61a))

## [0.26.0](https://github.com/dryvist/ansible-splunk/compare/v0.25.0...v0.26.0) (2026-07-07)


### Features

* **indexes:** add monitoring-program indexes and dedupe unifi_metrics ([#301](https://github.com/dryvist/ansible-splunk/issues/301)) ([f2959a9](https://github.com/dryvist/ansible-splunk/commit/f2959a92151e2aeca9a61e073cbe311bcd0a7aae))

## [0.25.0](https://github.com/dryvist/ansible-splunk/compare/v0.24.1...v0.25.0) (2026-07-07)


### Features

* **splunk:** add Splunkbase 8278 registry entry ([#298](https://github.com/dryvist/ansible-splunk/issues/298)) ([3667421](https://github.com/dryvist/ansible-splunk/commit/3667421415fde94c55b6e8b8146fda6c5e6f41a5))

## [0.24.1](https://github.com/dryvist/ansible-splunk/compare/v0.24.0...v0.24.1) (2026-07-05)


### Bug Fixes

* **playbooks:** align Splunk guest network with tofu inventory via guest agent ([#295](https://github.com/dryvist/ansible-splunk/issues/295)) ([5307125](https://github.com/dryvist/ansible-splunk/commit/5307125306623250b86b151eeb97093bb83f8477))

## [0.24.0](https://github.com/dryvist/ansible-splunk/compare/v0.23.0...v0.24.0) (2026-07-05)


### Features

* **alerts:** per-host LLM silence + LiteLLM router and model-eval alerts ([#294](https://github.com/dryvist/ansible-splunk/issues/294)) ([2dd80c4](https://github.com/dryvist/ansible-splunk/commit/2dd80c4ccafa72cb441b628ff2f87167151f787e))

## [0.23.0](https://github.com/dryvist/ansible-splunk/compare/v0.22.5...v0.23.0) (2026-07-03)


### Features

* add AI PR care caller (dep review + release highlights) ([#292](https://github.com/dryvist/ansible-splunk/issues/292)) ([60e647d](https://github.com/dryvist/ansible-splunk/commit/60e647ddfa0c4aa639a995771c2fc0eecbbf8045))

## [0.22.5](https://github.com/dryvist/ansible-splunk/compare/v0.22.4...v0.22.5) (2026-07-02)


### Bug Fixes

* **ci:** restore CI Fix auto-trigger as a thin cc-ci-fix wrapper ([ed61e6e](https://github.com/dryvist/ansible-splunk/commit/ed61e6e5b5aedb30301c2b417aa240f50d2fc948))

## [0.22.4](https://github.com/dryvist/ansible-splunk/compare/v0.22.3...v0.22.4) (2026-07-02)


### Bug Fixes

* point callers at renamed cc- reusable workflows ([5b9dd70](https://github.com/dryvist/ansible-splunk/commit/5b9dd701c01487e300138fac3ee813a7cfde9f6e))

## [0.22.3](https://github.com/dryvist/ansible-splunk/compare/v0.22.2...v0.22.3) (2026-06-22)


### Bug Fixes

* **splunk:** auto-reconcile admin password with SPLUNK_PASSWORD ([#282](https://github.com/dryvist/ansible-splunk/issues/282)) ([d3718b1](https://github.com/dryvist/ansible-splunk/commit/d3718b1eb039a10af1f4bc5db31c0a97bd2a5264))

## [0.22.2](https://github.com/dryvist/ansible-splunk/compare/v0.22.1...v0.22.2) (2026-06-22)


### Bug Fixes

* **ntp:** scope remote_tmp to chrony validate so site.yml deploys ([#274](https://github.com/dryvist/ansible-splunk/issues/274)) ([3196e35](https://github.com/dryvist/ansible-splunk/commit/3196e35a25ba8a9c2d0a53755080febddfcb3b65))

## [0.22.1](https://github.com/dryvist/ansible-splunk/compare/v0.22.0...v0.22.1) (2026-06-21)


### Bug Fixes

* **splunk:** repoint Splunkbase sync to object-storage (RustFS) ([#276](https://github.com/dryvist/ansible-splunk/issues/276)) ([b318baa](https://github.com/dryvist/ansible-splunk/commit/b318baa86045852065eade5c9bb823ad0d6616a0))

## [0.22.0](https://github.com/dryvist/ansible-splunk/compare/v0.21.0...v0.22.0) (2026-06-20)


### Features

* **ci:** re-validate inventory data contract on upstream release ([#275](https://github.com/dryvist/ansible-splunk/issues/275)) ([398b9f7](https://github.com/dryvist/ansible-splunk/commit/398b9f7a2b16b54bc4ea062e32952f54588907ba))

## [0.21.0](https://github.com/dryvist/ansible-splunk/compare/v0.20.0...v0.21.0) (2026-06-20)


### Features

* **splunk:** always-latest Splunkbase apps, air-gapped; fix install-once ([4096c02](https://github.com/dryvist/ansible-splunk/commit/4096c020f614e5122d64329a1ad82f8770636c77))

## [0.20.0](https://github.com/dryvist/ansible-splunk/compare/v0.19.3...v0.20.0) (2026-06-20)


### Features

* **inventory:** make S3 the sole live inventory source ([68492c2](https://github.com/dryvist/ansible-splunk/commit/68492c24868090d1f1cd9ea894604697c1fc9e47))

## [0.19.3](https://github.com/dryvist/ansible-splunk/compare/v0.19.2...v0.19.3) (2026-06-20)


### Bug Fixes

* **splunk:** rename metric index netmon -&gt; netmon_metrics ([#269](https://github.com/dryvist/ansible-splunk/issues/269)) ([1b110e0](https://github.com/dryvist/ansible-splunk/commit/1b110e0c4764b4d8dd7bf2e3b7bef2cef6d82859))

## [0.19.2](https://github.com/dryvist/ansible-splunk/compare/v0.19.1...v0.19.2) (2026-06-18)


### Bug Fixes

* **deps:** widen community.general ceiling to major (&lt;14.0.0) ([#265](https://github.com/dryvist/ansible-splunk/issues/265)) ([cde2389](https://github.com/dryvist/ansible-splunk/commit/cde2389d12800d78c6a2669515c720e3d5765dfd))

## [0.19.1](https://github.com/dryvist/ansible-splunk/compare/v0.19.0...v0.19.1) (2026-06-15)


### Bug Fixes

* **hec:** make per-index token activation work when HEC_NAMESPACE is set ([#260](https://github.com/dryvist/ansible-splunk/issues/260)) ([cee89e2](https://github.com/dryvist/ansible-splunk/commit/cee89e2045a93738eff98351198db2cbe04dbb52))

## [0.19.0](https://github.com/dryvist/ansible-splunk/compare/v0.18.0...v0.19.0) (2026-06-14)


### Features

* **hec:** decouple legacy token from namespace; use core to_uuid ([#256](https://github.com/dryvist/ansible-splunk/issues/256)) ([b80d1d4](https://github.com/dryvist/ansible-splunk/commit/b80d1d4560923579caa7e298ab62375d2b6537e6))
* **indexes:** add unifi_metrics + make unifi_metrics/netmon metric-datatype ([#255](https://github.com/dryvist/ansible-splunk/issues/255)) ([0f10945](https://github.com/dryvist/ansible-splunk/commit/0f109459fe1ade183f40fa67996034cef1baaa76))

## [0.18.0](https://github.com/dryvist/ansible-splunk/compare/v0.17.0...v0.18.0) (2026-06-14)


### Features

* **indexes:** add unifi_metrics index (90-day) for UniFi controller telemetry ([#253](https://github.com/dryvist/ansible-splunk/issues/253)) ([8d00e33](https://github.com/dryvist/ansible-splunk/commit/8d00e3340dd54fb59d7a22e9f65bb77aad21e933))

## [0.17.0](https://github.com/dryvist/ansible-splunk/compare/v0.16.0...v0.17.0) (2026-06-13)


### Features

* **splunk:** netflow index -&gt; 90-day retention + 50 GB cap ([#251](https://github.com/dryvist/ansible-splunk/issues/251)) ([65d14e7](https://github.com/dryvist/ansible-splunk/commit/65d14e7454c1d27be698ad9bef6eed6f06835011))

## [0.16.0](https://github.com/dryvist/ansible-splunk/compare/v0.15.0...v0.16.0) (2026-06-12)


### Features

* **indexes:** add llm index + pipeline-silence and manager-panic alerts ([#246](https://github.com/dryvist/ansible-splunk/issues/246)) ([3283b30](https://github.com/dryvist/ansible-splunk/commit/3283b30949e8a5d425a8f9193bf369addd45733e))
* **inventory:** resolve inventory S3-first via amazon.aws; DNS-first static fallback ([#249](https://github.com/dryvist/ansible-splunk/issues/249)) ([c3c26a8](https://github.com/dryvist/ansible-splunk/commit/c3c26a8caa56852eba7851739987ae5478405032))


### Bug Fixes

* **inventory:** remove dead cloud.terraform plugin enable; scrub deleted-script references ([#250](https://github.com/dryvist/ansible-splunk/issues/250)) ([24000b9](https://github.com/dryvist/ansible-splunk/commit/24000b96aeb2a6d34f12b6ba27ad12bd4f067c2d))

## [0.15.0](https://github.com/dryvist/ansible-splunk/compare/v0.14.4...v0.15.0) (2026-06-10)


### Features

* **indexes:** add netmon index with 90-day retention ([#244](https://github.com/dryvist/ansible-splunk/issues/244)) ([c44a1d8](https://github.com/dryvist/ansible-splunk/commit/c44a1d89cd224a911bccd726f9083d49dbe3c655))

## [0.14.4](https://github.com/dryvist/ansible-splunk/compare/v0.14.3...v0.14.4) (2026-06-03)


### Bug Fixes

* repoint retired-repo references to live canonical repos ([#239](https://github.com/dryvist/ansible-splunk/issues/239)) ([96f6a9f](https://github.com/dryvist/ansible-splunk/commit/96f6a9f16d9bc01d23732e7f9b9902ca84bf27f8))

## [0.14.3](https://github.com/dryvist/ansible-splunk/compare/v0.14.2...v0.14.3) (2026-06-03)


### Bug Fixes

* **release-please:** inherit dryvist/.github org-native caller ([#237](https://github.com/dryvist/ansible-splunk/issues/237)) ([06a70e0](https://github.com/dryvist/ansible-splunk/commit/06a70e06904725f721a1b68ed8b173d08e3c4796))

## [0.14.2](https://github.com/dryvist/ansible-splunk/compare/v0.14.1...v0.14.2) (2026-06-01)


### Bug Fixes

* **ci:** retarget reusable-workflow uses: refs to current org homes ([#230](https://github.com/dryvist/ansible-splunk/issues/230)) ([2ece34f](https://github.com/dryvist/ansible-splunk/commit/2ece34fb24bd40a3cc5dfecdd8f90186365c4afe))

## [0.14.1](https://github.com/JacobPEvans/ansible-splunk/compare/v0.14.0...v0.14.1) (2026-05-25)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins [aw:gh-aw-pin-refresh] ([#226](https://github.com/JacobPEvans/ansible-splunk/issues/226)) ([fdc79a5](https://github.com/JacobPEvans/ansible-splunk/commit/fdc79a538c1e2bf62b69804e975a2432f22df37e))

## [0.14.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.13.0...v0.14.0) (2026-05-24)


### Features

* **splunk:** add macOS Cribl Edge silence-detector saved search ([774cdf2](https://github.com/JacobPEvans/ansible-splunk/commit/774cdf2f857b4cce9521975f1b0f3e8b941e373f))

## [0.13.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.8...v0.13.0) (2026-05-24)


### Features

* **ntp:** vendor ntp role and configure Splunk VM client ([#203](https://github.com/JacobPEvans/ansible-splunk/issues/203)) ([4a464a3](https://github.com/JacobPEvans/ansible-splunk/commit/4a464a346ec449d99ace163286182eb6d56a7cb8)), closes [#200](https://github.com/JacobPEvans/ansible-splunk/issues/200)

## [0.12.8](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.7...v0.12.8) (2026-05-24)


### Bug Fixes

* **pre-commit:** exclude release-please CHANGELOG.md from markdownlint ([#220](https://github.com/JacobPEvans/ansible-splunk/issues/220)) ([a40f964](https://github.com/JacobPEvans/ansible-splunk/commit/a40f964d37be6a9e306f05a6b22363981ce8f695))

## [0.12.7](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.6...v0.12.7) (2026-05-22)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#208](https://github.com/JacobPEvans/ansible-splunk/issues/208)) ([64dc073](https://github.com/JacobPEvans/ansible-splunk/commit/64dc073fd9a060e985bb6be9de980aa5670ed77b))

## [0.12.6](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.5...v0.12.6) (2026-05-18)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#205](https://github.com/JacobPEvans/ansible-splunk/issues/205)) ([7a797bd](https://github.com/JacobPEvans/ansible-splunk/commit/7a797bd7b022f3cb27f5ad10cba99f674db67f57))

## [0.12.5](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.4...v0.12.5) (2026-05-14)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#201](https://github.com/JacobPEvans/ansible-splunk/issues/201)) ([944454a](https://github.com/JacobPEvans/ansible-splunk/commit/944454a5377b87068c860da7595d7bf32496a039))

## [0.12.4](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.3...v0.12.4) (2026-05-11)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#197](https://github.com/JacobPEvans/ansible-splunk/issues/197)) ([fe05bcd](https://github.com/JacobPEvans/ansible-splunk/commit/fe05bcd80f991b34df205b4a6004773b11f6cae2))

## [0.12.3](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.2...v0.12.3) (2026-05-07)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#194](https://github.com/JacobPEvans/ansible-splunk/issues/194)) ([16a18fc](https://github.com/JacobPEvans/ansible-splunk/commit/16a18fcc6600b245ed530fc3d48c0ba911254e73))

## [0.12.2](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.1...v0.12.2) (2026-05-04)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#191](https://github.com/JacobPEvans/ansible-splunk/issues/191)) ([c28e4d0](https://github.com/JacobPEvans/ansible-splunk/commit/c28e4d0e7e40e13a8f08906a9cb3878d615870b3))

## [0.12.1](https://github.com/JacobPEvans/ansible-splunk/compare/v0.12.0...v0.12.1) (2026-05-03)


### Bug Fixes

* **ci:** remove deprecated app-id secret passthrough ([6ef226f](https://github.com/JacobPEvans/ansible-splunk/commit/6ef226f39bf5ab3dbd2674034d240d496524a476))

## [0.12.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.9...v0.12.0) (2026-05-03)

### Features

* **splunk_docker:** add mac_perf index ([#184](https://github.com/JacobPEvans/ansible-splunk/issues/184)) ([6acc906](https://github.com/JacobPEvans/ansible-splunk/commit/6acc9069266771e24050f79f2eedb2e1aaa3303c))
* **splunk_docker:** wire TA-slack-add-on-for-splunk into addons registry ([#186](https://github.com/JacobPEvans/ansible-splunk/issues/186)) ([f93e5e0](https://github.com/JacobPEvans/ansible-splunk/commit/f93e5e01b8d2f1c763d1740c9454e61a0e7fa05b))

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#188](https://github.com/JacobPEvans/ansible-splunk/issues/188)) ([a884904](https://github.com/JacobPEvans/ansible-splunk/commit/a884904cd6cf006d5e8437b44fb65e7c2e8e65fa))

## [0.11.9](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.8...v0.11.9) (2026-04-29)

### Bug Fixes

* **splunk_docker:** create host splunk user/group matching container UID ([#182](https://github.com/JacobPEvans/ansible-splunk/issues/182)) ([446056d](https://github.com/JacobPEvans/ansible-splunk/commit/446056de2fe85387b338b8b799f1813a29e408dc))

## [0.11.8](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.7...v0.11.8) (2026-04-28)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#179](https://github.com/JacobPEvans/ansible-splunk/issues/179)) ([9a3f9b8](https://github.com/JacobPEvans/ansible-splunk/commit/9a3f9b8221bcd00efd5da693f0e503b3aa3b428f))

## [0.11.7](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.6...v0.11.7) (2026-04-26)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([88c409b](https://github.com/JacobPEvans/ansible-splunk/commit/88c409b9c3286a4703f9d0f85ea064eb89f3ae8f))

## [0.11.6](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.5...v0.11.6) (2026-04-24)

### Bug Fixes

* update CI badge links to point to ci-gate.yml ([#166](https://github.com/JacobPEvans/ansible-splunk/issues/166)) ([6645415](https://github.com/JacobPEvans/ansible-splunk/commit/6645415a96fab58b366f1463ee33d38fc1c8801f))

## [0.11.5](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.4...v0.11.5) (2026-04-24)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#170](https://github.com/JacobPEvans/ansible-splunk/issues/170)) ([8254d30](https://github.com/JacobPEvans/ansible-splunk/commit/8254d300770f62f5ae64a126b12cae2969eae708))

## [0.11.4](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.3...v0.11.4) (2026-04-21)

### Bug Fixes

* **ci:** add gh-aw-pin-refresh workflow and recompile lock files ([af66071](https://github.com/JacobPEvans/ansible-splunk/commit/af6607151e1b8516e23a0301336a408ab069005b))

## [0.11.3](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.2...v0.11.3) (2026-04-13)

### Bug Fixes

* add automation bots to AI Moderator skip-bots ([#152](https://github.com/JacobPEvans/ansible-splunk/issues/152)) ([7bbd048](https://github.com/JacobPEvans/ansible-splunk/commit/7bbd0482ab672e0efab0f6e1db14e09a579d2ffc))

## [0.11.2](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.1...v0.11.2) (2026-04-13)

### Bug Fixes

* **gh-aw:** recompile agentic workflow lock files with v0.68.1 ([d83f93c](https://github.com/JacobPEvans/ansible-splunk/commit/d83f93c7509937fa3ea53b308cfc7b8728601aae))

## [0.11.1](https://github.com/JacobPEvans/ansible-splunk/compare/v0.11.0...v0.11.1) (2026-04-13)

### Bug Fixes

* correct MCP Server config and restore per-index HEC tokens ([#140](https://github.com/JacobPEvans/ansible-splunk/issues/140)) ([24614d8](https://github.com/JacobPEvans/ansible-splunk/commit/24614d8159f31385ccb793bc27a26ebb8fe4bced))

## [0.11.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.10.0...v0.11.0) (2026-04-12)

## [0.10.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.9.0...v0.10.0) (2026-04-11)

### Features

* **splunk:** object-storage add-on registry + Splunkbase auto-sync ([7364448](https://github.com/JacobPEvans/ansible-splunk/commit/736444891f658d374e85329b5fecb47cc5612a9d))

## [0.9.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.8.1...v0.9.0) (2026-04-09)

### Features

* add object-storage artifact store + propagate terraform_data to all hosts ([#124](https://github.com/JacobPEvans/ansible-splunk/issues/124)) ([804eb55](https://github.com/JacobPEvans/ansible-splunk/commit/804eb55dc49aeea7561db51375c5c9efae4f6d6e))
* add object-storage artifact store for custom add-on downloads ([#118](https://github.com/JacobPEvans/ansible-splunk/issues/118)) ([20a1efe](https://github.com/JacobPEvans/ansible-splunk/commit/20a1efeae4e451eb8fc132a460a1883ca42b8d12))

## [0.8.1](https://github.com/JacobPEvans/ansible-splunk/compare/v0.8.0...v0.8.1) (2026-04-07)

### Bug Fixes

* restructure CLAUDE.md from wiki to rulebook ([#120](https://github.com/JacobPEvans/ansible-splunk/issues/120)) ([09c4b5b](https://github.com/JacobPEvans/ansible-splunk/commit/09c4b5b3312f6fc4202b29a7134cc9f29e911f80))

## [0.8.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.7.0...v0.8.0) (2026-04-07)

### Features

* add AI merge gate and Copilot setup steps ([#119](https://github.com/JacobPEvans/ansible-splunk/issues/119)) ([a6547da](https://github.com/JacobPEvans/ansible-splunk/commit/a6547da10c472819a05e3e0e4161960257f1c62c))

## [0.7.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.6.5...v0.7.0) (2026-04-04)

### Features

* add ai and claude Splunk indexes ([#24](https://github.com/JacobPEvans/ansible-splunk/issues/24)) ([a240deb](https://github.com/JacobPEvans/ansible-splunk/commit/a240deb625a5bdced46de42a30c0013ac63f0290))
* add daily repo health audit agentic workflow ([#91](https://github.com/JacobPEvans/ansible-splunk/issues/91)) ([d7e0880](https://github.com/JacobPEvans/ansible-splunk/commit/d7e08806a03481984477c529b8a1da68b9e80c88))
* add gemini, openai, and vscode splunk indexes ([#72](https://github.com/JacobPEvans/ansible-splunk/issues/72)) ([8a7116b](https://github.com/JacobPEvans/ansible-splunk/commit/8a7116b62f6566b357244a8800bda1ad9d92682f))
* add gh-aw agentic workflows for CI, security, and moderation ([#61](https://github.com/JacobPEvans/ansible-splunk/issues/61)) ([75ad4bc](https://github.com/JacobPEvans/ansible-splunk/commit/75ad4bcbf6d0e3733d93654e12429395c81727ee))
* add JRE-21 and Splunk DB Connect ([#30](https://github.com/JacobPEvans/ansible-splunk/issues/30)) ([b682eab](https://github.com/JacobPEvans/ansible-splunk/commit/b682eabf173da9663ad00ef82cd418dc77903b83))
* add MCP client config, best practices docs, and splunk.splunk role ([#51](https://github.com/JacobPEvans/ansible-splunk/issues/51)) ([2791192](https://github.com/JacobPEvans/ansible-splunk/commit/2791192419557a19b3b96560ba45bc0955a0e529))
* add PSC, MLTK, and DSDL validation checks ([#49](https://github.com/JacobPEvans/ansible-splunk/issues/49)) ([c9338d5](https://github.com/JacobPEvans/ansible-splunk/commit/c9338d57d489750a1d5d25103febaad9998d6d9d))
* add scheduled AI workflow callers ([#69](https://github.com/JacobPEvans/ansible-splunk/issues/69)) ([b04201e](https://github.com/JacobPEvans/ansible-splunk/commit/b04201e35b6d76ae63f1bdf3aad4915033659a83))
* add AI Observability packages v1.0.0 ([#86](https://github.com/JacobPEvans/ansible-splunk/issues/86)) ([cd61bba](https://github.com/JacobPEvans/ansible-splunk/commit/cd61bbad03534d86920bbdd26783aa5bbdd49a7f))
* adopt conventional branch standard (feature/, bugfix/, chore/) ([#66](https://github.com/JacobPEvans/ansible-splunk/issues/66)) ([0702858](https://github.com/JacobPEvans/ansible-splunk/commit/0702858d7267d996ee33d36ba926357cff52d586))
* auto-configure DB Connect JAVA_HOME ([#52](https://github.com/JacobPEvans/ansible-splunk/issues/52)) ([e0fd0d5](https://github.com/JacobPEvans/ansible-splunk/commit/e0fd0d52d8ad5c10d5361fb7f7db0365ddde1327))
* Complete Splunk automation migration from terraform-proxmox ([#3](https://github.com/JacobPEvans/ansible-splunk/issues/3)) ([86f6ca0](https://github.com/JacobPEvans/ansible-splunk/commit/86f6ca06fc08d8c9ade01cb097f4068825545195))
* configure HEC token via inputs.conf template ([#31](https://github.com/JacobPEvans/ansible-splunk/issues/31)) ([74cc915](https://github.com/JacobPEvans/ansible-splunk/commit/74cc91569805c84beb10bcf2cdad0e1c9194ebd2))
* consolidate Splunk Docker deployment from ansible-proxmox-apps ([a1475a8](https://github.com/JacobPEvans/ansible-splunk/commit/a1475a8e3fb3cd23e97b67dfe1354fc7d0feba8e))
* deploy Splunk MCP Server for AI assistant integration ([#50](https://github.com/JacobPEvans/ansible-splunk/issues/50)) ([0ff84fa](https://github.com/JacobPEvans/ansible-splunk/commit/0ff84fa8ba8adfc21d703cd7778daaf17307e37c))
* disable automatic triggers on Claude-executing workflows ([b1f34ce](https://github.com/JacobPEvans/ansible-splunk/commit/b1f34ce0b06559ceaca650cc6ef7f0a9baf71d6f))
* download AI Observability add-ons from GitHub Releases automatically ([#89](https://github.com/JacobPEvans/ansible-splunk/issues/89)) ([81565a0](https://github.com/JacobPEvans/ansible-splunk/commit/81565a04e8f3ab5f05a69b3f1bfa7b1c201313ad))
* enforce required Splunk apps with fail-fast validation ([#90](https://github.com/JacobPEvans/ansible-splunk/issues/90)) ([c13e27d](https://github.com/JacobPEvans/ansible-splunk/commit/c13e27d24bf94f94122ac44f1785822a80f33cd7))
* **indexes:** add netflow index for NetFlow/IPFIX data ([#16](https://github.com/JacobPEvans/ansible-splunk/issues/16)) ([7b2435b](https://github.com/JacobPEvans/ansible-splunk/commit/7b2435b48aadb7c646bf33081215c133b256b2d2))
* per-index HEC tokens via UUID v5 derivation ([8baabc3](https://github.com/JacobPEvans/ansible-splunk/commit/8baabc3288fa4f3ebcdbf09b2d98a2a5e72cc702))
* pipeline sync - standardize env vars, fix HEC config ([#19](https://github.com/JacobPEvans/ansible-splunk/issues/19)) ([f54ed53](https://github.com/JacobPEvans/ansible-splunk/commit/f54ed53341ce3e13f4a63c0b5a91630a3560045b))
* refactor app management with Splunkbase registry and expose management port ([#48](https://github.com/JacobPEvans/ansible-splunk/issues/48)) ([9331708](https://github.com/JacobPEvans/ansible-splunk/commit/93317082f189579620c09a89d41032e0d701c24e))
* **renovate:** extend shared preset, remove duplicated rules ([7a21afb](https://github.com/JacobPEvans/ansible-splunk/commit/7a21afb124a8c96e1f7f3670dfedcdd349521560))

### Bug Fixes

* add Nix dev shell tool execution rule ([#106](https://github.com/JacobPEvans/ansible-splunk/issues/106)) ([3e3b08f](https://github.com/JacobPEvans/ansible-splunk/commit/3e3b08f8e3236db17e3a230e2dc7c4278531a74b))
* add Python 3.9 for Splunk compatibility ([1f31a00](https://github.com/JacobPEvans/ansible-splunk/commit/1f31a00839c9f0be7a22806eaf66e43869be2ddd))
* add python3-requests for community.docker modules ([fd53f27](https://github.com/JacobPEvans/ansible-splunk/commit/fd53f277831bce17f41e8cd485448ec78880a9c1))
* add systemd restart policy for Docker daemon ([#108](https://github.com/JacobPEvans/ansible-splunk/issues/108)) ([b7c1187](https://github.com/JacobPEvans/ansible-splunk/commit/b7c118756c14b795138deba6deaeef33d57d2b9b))
* address CI failures ([e29fd74](https://github.com/JacobPEvans/ansible-splunk/commit/e29fd745303d948f1947f93f6747b59c441ea037))
* address PR [#8](https://github.com/JacobPEvans/ansible-splunk/issues/8) review feedback on Splunk Docker deployment ([416833d](https://github.com/JacobPEvans/ansible-splunk/commit/416833db90c5a75bc47c65099f2eb5f155bef07a))
* allow all custom indexes in HEC token ([#32](https://github.com/JacobPEvans/ansible-splunk/issues/32)) ([70e538c](https://github.com/JacobPEvans/ansible-splunk/commit/70e538c9a13899061b1366be8f0e2df1ef64b958))
* automate Splunkbase app downloads via REST API ([#115](https://github.com/JacobPEvans/ansible-splunk/issues/115)) ([9129338](https://github.com/JacobPEvans/ansible-splunk/commit/9129338fea7c85d80bb0b2cabf072a2cc04fbb7b))
* **ci:** add pull-requests: write for release-please auto-approval ([#97](https://github.com/JacobPEvans/ansible-splunk/issues/97)) ([c2112c1](https://github.com/JacobPEvans/ansible-splunk/commit/c2112c1878dd6502c8fd029c5b0607334c13e135))
* **ci:** implement Merge Gatekeeper pattern with ci-gate ([#93](https://github.com/JacobPEvans/ansible-splunk/issues/93)) ([90a173b](https://github.com/JacobPEvans/ansible-splunk/commit/90a173b864aa175072e881a9fc6451bdc39eacaa))
* **ci:** use GitHub App token for release-please to trigger CI Gate ([#92](https://github.com/JacobPEvans/ansible-splunk/issues/92)) ([4ac143f](https://github.com/JacobPEvans/ansible-splunk/commit/4ac143f043c041d1640f3e1c190c9494ce043c21))
* complete pipeline sync - license, inventory paths, HEC config ([#20](https://github.com/JacobPEvans/ansible-splunk/issues/20)) ([ce3ed22](https://github.com/JacobPEvans/ansible-splunk/commit/ce3ed22b933e2885d3a17f4e1b190cebc57a7070))
* correct cloud.terraform version to 2.1.0 ([f01422e](https://github.com/JacobPEvans/ansible-splunk/commit/f01422ec2f45a6b138dfbdb21f5968907f9fed9a))
* correct HEC protocol documentation from HTTP to HTTPS ([#95](https://github.com/JacobPEvans/ansible-splunk/issues/95)) ([c91a757](https://github.com/JacobPEvans/ansible-splunk/commit/c91a757958ebe4f1bdf847e339f527ec2a23ced2))
* disable internet access checks for air-gapped Splunk VM ([#23](https://github.com/JacobPEvans/ansible-splunk/issues/23)) ([b37397e](https://github.com/JacobPEvans/ansible-splunk/commit/b37397e448af0f844557dadd07116609c75ad188))
* **firewall:** disable guest iptables in favor of Proxmox firewall ([#14](https://github.com/JacobPEvans/ansible-splunk/issues/14)) ([21a743e](https://github.com/JacobPEvans/ansible-splunk/commit/21a743e4e7b265dd9ca9e8822e00dbb9479b8520))
* grant contents: write for release-please workflow ([d5b6ec2](https://github.com/JacobPEvans/ansible-splunk/commit/d5b6ec25392427b202cbb92a37bb8218f3dad977))
* **inventory:** correct splunk_vm key path in load_terraform.yml ([#25](https://github.com/JacobPEvans/ansible-splunk/issues/25)) ([a747d47](https://github.com/JacobPEvans/ansible-splunk/commit/a747d472d9e9edef1cc3aedabb088f95f93c453c))
* make Molecule idempotence check deterministic ([#55](https://github.com/JacobPEvans/ansible-splunk/issues/55)) ([b8b9741](https://github.com/JacobPEvans/ansible-splunk/commit/b8b97413bf35934d6256ebc7e8d6e55dfcaf08aa))
* make Splunk Docker deployment idempotent and enable SSL ([f50eef3](https://github.com/JacobPEvans/ansible-splunk/commit/f50eef3f3dbb539038ca9339ca20a2ce8cef12fe))
* migrate release-please config to packages format ([4090064](https://github.com/JacobPEvans/ansible-splunk/commit/4090064b5895eafd967198f7979c9ec33be3d37a))
* pin ansible-core&gt;=2.16,&lt;2.18 for compatibility ([d4f90a9](https://github.com/JacobPEvans/ansible-splunk/commit/d4f90a933c3c361bbcb3f9f39ce136b13099658c))
* pin Docker SDK versions for Molecule CI compatibility ([897b5d4](https://github.com/JacobPEvans/ansible-splunk/commit/897b5d4e2fa506197b6321a88d4fe4348312e393))
* remove claude-review workflow ([#114](https://github.com/JacobPEvans/ansible-splunk/issues/114)) ([9d6f157](https://github.com/JacobPEvans/ansible-splunk/commit/9d6f157b4f6c9afd8d3ea19dcf46a52e8fce577b))
* remove Python 3.9, use syntax-only molecule test ([294357a](https://github.com/JacobPEvans/ansible-splunk/commit/294357a871870ad7217f33fdfadd88558978b4e5))
* remove quotes from inputs.conf values and add post-restart health check ([#34](https://github.com/JacobPEvans/ansible-splunk/issues/34)) ([65c3fd3](https://github.com/JacobPEvans/ansible-splunk/commit/65c3fd374cc7a3fa50a8f7ba7995d6a578682e9b))
* set ANSIBLE_COLLECTIONS_PATH for molecule tests ([d6a9288](https://github.com/JacobPEvans/ansible-splunk/commit/d6a9288fb50f4b4c6167cf4a20dd7582a928587e))
* support Python 3.9 and fix Docker-in-Docker storage ([0bed704](https://github.com/JacobPEvans/ansible-splunk/commit/0bed7047e788dfd7a55a7b03f4b2cfb426f89b3b))
* update SSH configuration and inventory for Splunk VM ([2ac5dde](https://github.com/JacobPEvans/ansible-splunk/commit/2ac5ddea3f34d3ceb0fde1aaedc41b503dc389c2))
* update stale nix-config references to nix-ai ([#105](https://github.com/JacobPEvans/ansible-splunk/issues/105)) ([a657710](https://github.com/JacobPEvans/ansible-splunk/commit/a657710ca9d6589333be699bf32a11b3919c1e1f))
* use ansible_facts dict to avoid INJECT_FACTS_AS_VARS deprecation ([#33](https://github.com/JacobPEvans/ansible-splunk/issues/33)) ([b3f3bb0](https://github.com/JacobPEvans/ansible-splunk/commit/b3f3bb06b232c4cea1b3edddd5199683096abbfa))
* use flexible community.docker version and verify collections ([1d3bbe1](https://github.com/JacobPEvans/ansible-splunk/commit/1d3bbe1e19774bb58fb010af8d2957cc8c0e0952))
* use include_role in post_tasks so role defaults are available ([#35](https://github.com/JacobPEvans/ansible-splunk/issues/35)) ([09c79ec](https://github.com/JacobPEvans/ansible-splunk/commit/09c79ec2a12040b972111398c902c6f8f0a7c5b5))
* use nix-devenv ansible-apps shell instead of local flake.nix ([#110](https://github.com/JacobPEvans/ansible-splunk/issues/110)) ([d18a3ca](https://github.com/JacobPEvans/ansible-splunk/commit/d18a3ca7e65f6fa028e3f36413ecba376b607323))
* use packages attr, add doppler, gitignore .direnv ([#78](https://github.com/JacobPEvans/ansible-splunk/issues/78)) ([2a05c4f](https://github.com/JacobPEvans/ansible-splunk/commit/2a05c4f0f8bf50281e9c2e9bb13774bebb7bea1c))
* use role-prefixed variable names for ansible-lint compliance ([d1f9887](https://github.com/JacobPEvans/ansible-splunk/commit/d1f98872f710e78372935ca7e2c36e4a5c23cbc0))
* use selectattr 'defined' test for github_repo filter ([#101](https://github.com/JacobPEvans/ansible-splunk/issues/101)) ([409cdea](https://github.com/JacobPEvans/ansible-splunk/commit/409cdeae623b2f2d7789289c98d3bc89c60435ca))

### Performance

* **ci:** cut Molecule runtime from ~30min to ~8min ([#56](https://github.com/JacobPEvans/ansible-splunk/issues/56)) ([ef179a4](https://github.com/JacobPEvans/ansible-splunk/commit/ef179a40513e328f3feb59cfb3d18e9f80a2901a))

## [0.6.5](https://github.com/JacobPEvans/ansible-splunk/compare/v0.6.4...v0.6.5) (2026-04-04)

### Bug Fixes

* remove claude-review workflow ([#114](https://github.com/JacobPEvans/ansible-splunk/issues/114)) ([9d6f157](https://github.com/JacobPEvans/ansible-splunk/commit/9d6f157b4f6c9afd8d3ea19dcf46a52e8fce577b))

## [0.6.4](https://github.com/JacobPEvans/ansible-splunk/compare/v0.6.3...v0.6.4) (2026-03-31)

### Bug Fixes

* use nix-devenv ansible-apps shell instead of local flake.nix ([#110](https://github.com/JacobPEvans/ansible-splunk/issues/110)) ([d18a3ca](https://github.com/JacobPEvans/ansible-splunk/commit/d18a3ca7e65f6fa028e3f36413ecba376b607323))

## [0.6.3](https://github.com/JacobPEvans/ansible-splunk/compare/v0.6.2...v0.6.3) (2026-03-26)

### Bug Fixes

* add systemd restart policy for Docker daemon ([#108](https://github.com/JacobPEvans/ansible-splunk/issues/108)) ([b7c1187](https://github.com/JacobPEvans/ansible-splunk/commit/b7c118756c14b795138deba6deaeef33d57d2b9b))

## [0.6.2](https://github.com/JacobPEvans/ansible-splunk/compare/v0.6.1...v0.6.2) (2026-03-25)

### Bug Fixes

* add Nix dev shell tool execution rule ([#106](https://github.com/JacobPEvans/ansible-splunk/issues/106)) ([3e3b08f](https://github.com/JacobPEvans/ansible-splunk/commit/3e3b08f8e3236db17e3a230e2dc7c4278531a74b))
* update stale nix-config references to nix-ai ([#105](https://github.com/JacobPEvans/ansible-splunk/issues/105)) ([a657710](https://github.com/JacobPEvans/ansible-splunk/commit/a657710ca9d6589333be699bf32a11b3919c1e1f))

## [0.6.1](https://github.com/JacobPEvans/ansible-splunk/compare/v0.6.0...v0.6.1) (2026-03-20)

### Bug Fixes

* use selectattr 'defined' test for github_repo filter ([#101](https://github.com/JacobPEvans/ansible-splunk/issues/101)) ([409cdea](https://github.com/JacobPEvans/ansible-splunk/commit/409cdeae623b2f2d7789289c98d3bc89c60435ca))

## [0.6.0](https://github.com/JacobPEvans/ansible-splunk/compare/v0.5.0...v0.6.0) (2026-03-19)

### Features

* add daily repo health audit agentic workflow ([#91](https://github.com/JacobPEvans/ansible-splunk/issues/91)) ([d7e0880](https://github.com/JacobPEvans/ansible-splunk/commit/d7e08806a03481984477c529b8a1da68b9e80c88))
* add gemini, openai, and vscode splunk indexes ([#72](https://github.com/JacobPEvans/ansible-splunk/issues/72)) ([8a7116b](https://github.com/JacobPEvans/ansible-splunk/commit/8a7116b62f6566b357244a8800bda1ad9d92682f))
* add gh-aw agentic workflows for CI, security, and moderation ([#61](https://github.com/JacobPEvans/ansible-splunk/issues/61)) ([75ad4bc](https://github.com/JacobPEvans/ansible-splunk/commit/75ad4bcbf6d0e3733d93654e12429395c81727ee))
* add MCP client config, best practices docs, and splunk.splunk role ([#51](https://github.com/JacobPEvans/ansible-splunk/issues/51)) ([2791192](https://github.com/JacobPEvans/ansible-splunk/commit/2791192419557a19b3b96560ba45bc0955a0e529))
* add PSC, MLTK, and DSDL validation checks ([#49](https://github.com/JacobPEvans/ansible-splunk/issues/49)) ([c9338d5](https://github.com/JacobPEvans/ansible-splunk/commit/c9338d57d489750a1d5d25103febaad9998d6d9d))
* add scheduled AI workflow callers ([#69](https://github.com/JacobPEvans/ansible-splunk/issues/69)) ([b04201e](https://github.com/JacobPEvans/ansible-splunk/commit/b04201e35b6d76ae63f1bdf3aad4915033659a83))
* add AI Observability packages v1.0.0 ([#86](https://github.com/JacobPEvans/ansible-splunk/issues/86)) ([cd61bba](https://github.com/JacobPEvans/ansible-splunk/commit/cd61bbad03534d86920bbdd26783aa5bbdd49a7f))
* adopt conventional branch standard (feature/, bugfix/, chore/) ([#66](https://github.com/JacobPEvans/ansible-splunk/issues/66)) ([0702858](https://github.com/JacobPEvans/ansible-splunk/commit/0702858d7267d996ee33d36ba926357cff52d586))
* auto-configure DB Connect JAVA_HOME ([#52](https://github.com/JacobPEvans/ansible-splunk/issues/52)) ([e0fd0d5](https://github.com/JacobPEvans/ansible-splunk/commit/e0fd0d52d8ad5c10d5361fb7f7db0365ddde1327))
* deploy Splunk MCP Server for AI assistant integration ([#50](https://github.com/JacobPEvans/ansible-splunk/issues/50)) ([0ff84fa](https://github.com/JacobPEvans/ansible-splunk/commit/0ff84fa8ba8adfc21d703cd7778daaf17307e37c))
* disable automatic triggers on Claude-executing workflows ([b1f34ce](https://github.com/JacobPEvans/ansible-splunk/commit/b1f34ce0b06559ceaca650cc6ef7f0a9baf71d6f))
* download AI Observability add-ons from GitHub Releases automatically ([#89](https://github.com/JacobPEvans/ansible-splunk/issues/89)) ([81565a0](https://github.com/JacobPEvans/ansible-splunk/commit/81565a04e8f3ab5f05a69b3f1bfa7b1c201313ad))
* enforce required Splunk apps with fail-fast validation ([#90](https://github.com/JacobPEvans/ansible-splunk/issues/90)) ([c13e27d](https://github.com/JacobPEvans/ansible-splunk/commit/c13e27d24bf94f94122ac44f1785822a80f33cd7))
* per-index HEC tokens via UUID v5 derivation ([8baabc3](https://github.com/JacobPEvans/ansible-splunk/commit/8baabc3288fa4f3ebcdbf09b2d98a2a5e72cc702))
* **renovate:** extend shared preset, remove duplicated rules ([7a21afb](https://github.com/JacobPEvans/ansible-splunk/commit/7a21afb124a8c96e1f7f3670dfedcdd349521560))

### Bug Fixes

* **ci:** add pull-requests: write for release-please auto-approval ([#97](https://github.com/JacobPEvans/ansible-splunk/issues/97)) ([c2112c1](https://github.com/JacobPEvans/ansible-splunk/commit/c2112c1878dd6502c8fd029c5b0607334c13e135))
* **ci:** implement Merge Gatekeeper pattern with ci-gate ([#93](https://github.com/JacobPEvans/ansible-splunk/issues/93)) ([90a173b](https://github.com/JacobPEvans/ansible-splunk/commit/90a173b864aa175072e881a9fc6451bdc39eacaa))
* **ci:** use GitHub App token for release-please to trigger CI Gate ([#92](https://github.com/JacobPEvans/ansible-splunk/issues/92)) ([4ac143f](https://github.com/JacobPEvans/ansible-splunk/commit/4ac143f043c041d1640f3e1c190c9494ce043c21))
* correct HEC protocol documentation from HTTP to HTTPS ([#95](https://github.com/JacobPEvans/ansible-splunk/issues/95)) ([c91a757](https://github.com/JacobPEvans/ansible-splunk/commit/c91a757958ebe4f1bdf847e339f527ec2a23ced2))
* grant contents: write for release-please workflow ([d5b6ec2](https://github.com/JacobPEvans/ansible-splunk/commit/d5b6ec25392427b202cbb92a37bb8218f3dad977))
* make Molecule idempotence check deterministic ([#55](https://github.com/JacobPEvans/ansible-splunk/issues/55)) ([b8b9741](https://github.com/JacobPEvans/ansible-splunk/commit/b8b97413bf35934d6256ebc7e8d6e55dfcaf08aa))
* migrate release-please config to packages format ([4090064](https://github.com/JacobPEvans/ansible-splunk/commit/4090064b5895eafd967198f7979c9ec33be3d37a))
* use packages attr, add doppler, gitignore .direnv ([#78](https://github.com/JacobPEvans/ansible-splunk/issues/78)) ([2a05c4f](https://github.com/JacobPEvans/ansible-splunk/commit/2a05c4f0f8bf50281e9c2e9bb13774bebb7bea1c))

### Performance

* **ci:** cut Molecule runtime from ~30min to ~8min ([#56](https://github.com/JacobPEvans/ansible-splunk/issues/56)) ([ef179a4](https://github.com/JacobPEvans/ansible-splunk/commit/ef179a40513e328f3feb59cfb3d18e9f80a2901a))

## [Unreleased]

## [0.5.0] - 2026-02-26

### Added

* Configure HEC token via inputs.conf template (#31)
* Add JRE-21 and Splunk DB Connect support (#30)
* Add `ai` and `claude` Splunk indexes (#24)
* Add `netflow` index for NetFlow/IPFIX data (#16)
* Pipeline sync: standardize env vars, fix HEC config (#19)

### Fixed

* Use `include_role` in post_tasks so role defaults are available (#35)
* Remove quotes from inputs.conf values and add post-restart health check (#34)
* Use `ansible_facts` dict to avoid `INJECT_FACTS_AS_VARS` deprecation (#33)
* Allow all custom indexes in HEC token (#32)
* Correct `splunk_vm` key path in `load_terraform.yml` (#25)
* Disable internet access checks for air-gapped Splunk VM (#23)
* Complete pipeline sync: license, inventory paths, HEC config (#20)
* Disable guest iptables in favor of Proxmox firewall (#14)

### Changed

* Rewrite README for accuracy and AI-agent readability (fixes role name,
  retention values, variable names, and missing indexes)
* Config standardization and CI dedup (#37)
* Consolidated to single `splunk_docker` role (previously multiple roles)
* All variable names prefixed with `splunk_docker_` for ansible-lint compliance

## [0.2.0] - 2026-01-18

### Fixed

* **BREAKING**: Fixed Doppler secret retrieval - now correctly uses
  `SPLUNK_PASSWORD` and `SPLUNK_HEC_TOKEN` environment variables instead
  of incorrectly using `DOPPLER_TOKEN` value as credentials
* Improved error message for missing environment variables with usage hint

### Added

* Dynamic Terraform inventory integration via `load_terraform.yml` playbook
* `scripts/sync-terraform-inventory.sh` script to export Terraform outputs
* Validation playbook (`playbooks/validate.yml`) for deployed Splunk instances
* Molecule test framework with Docker driver for automated testing
* GitHub Actions workflows for linting, molecule tests, and syntax validation
* CONTRIBUTING.md with development guidelines
* CHANGELOG.md for version tracking

### Changed

* `playbooks/site.yml` now imports dynamic inventory before deployment
* `inventory/hosts.yml` updated to support both static and dynamic inventory
* README.md enhanced with testing, CI/CD, and Doppler setup documentation

## [0.1.0] - 2026-01-17

Initial release with core Splunk Enterprise deployment automation.

**Features:**

* Splunk Enterprise 9.1.1 deployment automation
* Data disk mounting and formatting for persistent storage
* Index configuration (main, `_internal`, `_audit`)
* HTTP Event Collector (HEC) input setup
* Syslog input configuration on port 1514
* Systemd service management with boot-start
* Admin password and HEC token from Doppler
* Comprehensive README documentation
* Pre-commit hooks for YAML and markdown linting
* ansible-lint configuration
