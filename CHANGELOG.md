# Changelog

## [1.1.1](https://github.com/juissi-t/in-game-messages/compare/v1.1.0...v1.1.1) (2026-12-03)


### Documentation

* use version 1.1.0 in the Kubernetes example ([#535](https://github.com/juissi-t/in-game-messages/issues/535)) ([18e07dc](https://github.com/juissi-t/in-game-messages/commit/18e07dc3c5cada8292a19db28452d51cc4911869))

## [1.1.0](https://github.com/juissi-t/in-game-messages/compare/v1.0.1...v1.1.0) (2026-12-03)


### Features

* add options to preview messages and to skip old ones ([#530](https://github.com/juissi-t/in-game-messages/issues/530)) ([7543a4d](https://github.com/juissi-t/in-game-messages/commit/7543a4d76715ffe07190ca9d8736eddb3a6e250e))
* send messages from all running games ([#531](https://github.com/juissi-t/in-game-messages/issues/531)) ([30a2ed3](https://github.com/juissi-t/in-game-messages/commit/30a2ed3a8b8085f298ce1fb3d70dd5b306521c52))
* send messages to Discord using a webhook ([#532](https://github.com/juissi-t/in-game-messages/issues/532)) ([34cca24](https://github.com/juissi-t/in-game-messages/commit/34cca2458cc7c31ec66541e7d4b607fa7cc4d0b2))

## [1.0.1](https://github.com/juissi-t/in-game-messages/compare/v1.0.0...v1.0.1) (2026-12-03)


### Bug Fixes

* export messages of all players and escape Slack messages ([#526](https://github.com/juissi-t/in-game-messages/issues/526)) ([9502345](https://github.com/juissi-t/in-game-messages/commit/95023459073f333ad3feb034ac9822ee94c09171))
* report failures with exit codes and fix CLI options ([#523](https://github.com/juissi-t/in-game-messages/issues/523)) ([9c3c117](https://github.com/juissi-t/in-game-messages/commit/9c3c117a3eb6a406e5d69415ad11c31f540cbea5))
* send Discord messages without a gateway connection ([#524](https://github.com/juissi-t/in-game-messages/issues/524)) ([2e0e287](https://github.com/juissi-t/in-game-messages/commit/2e0e287f31abb4be0b652e7ed4500241fac64102))


### Documentation

* add an example for running in Kubernetes ([#525](https://github.com/juissi-t/in-game-messages/issues/525)) ([023d8fb](https://github.com/juissi-t/in-game-messages/commit/023d8fb7f3fe55e8c4b2ac91bda168485ea37ede))

## [1.0.0](https://github.com/juissi-t/in-game-messages/compare/v0.5.2...v1.0.0) (2026-12-03)


### ⚠ BREAKING CHANGES

* Python 3.11 and 3.12 are no longer supported.

### Build System

* modernize tooling with uv, Ruff, ty and mise ([#513](https://github.com/juissi-t/in-game-messages/issues/513)) ([cd5e915](https://github.com/juissi-t/in-game-messages/commit/cd5e915671a1f172f0f06429855ae3af9c267f47))

## [0.5.2](https://github.com/juissi-t/in-game-messages/compare/v0.5.1...v0.5.2) (2026-12-02)


### Bug Fixes

* **deps:** bump black from 26.5.1 to 26.10.1 ([#502](https://github.com/juissi-t/in-game-messages/issues/502)) ([432d254](https://github.com/juissi-t/in-game-messages/commit/432d254756816621b4219025ba7cc55c9bdb7c7c))
* **deps:** bump flake8 from 7.3.0 to 7.4.1 ([#498](https://github.com/juissi-t/in-game-messages/issues/498)) ([25c74d5](https://github.com/juissi-t/in-game-messages/commit/25c74d5ca94f0ac3faf1455f414b58c355ce7bd3))
* **deps:** bump flake8 from 7.4.1 to 7.5.0 ([#508](https://github.com/juissi-t/in-game-messages/issues/508)) ([0c42105](https://github.com/juissi-t/in-game-messages/commit/0c4210589d90eeeb2cf2a794b734f4809655692f))
* **deps:** bump mypy from 2.3.0 to 2.3.1 ([#497](https://github.com/juissi-t/in-game-messages/issues/497)) ([a0597cb](https://github.com/juissi-t/in-game-messages/commit/a0597cbf755f541502271cb10c34c6409ac82efa))
* **deps:** bump mypy from 2.4.0 to 2.4.1 ([#506](https://github.com/juissi-t/in-game-messages/issues/506)) ([907702e](https://github.com/juissi-t/in-game-messages/commit/907702eb6d52bef370fd83c07cc312e9cd0e8c14))
* **deps:** bump pylint from 4.0.5 to 4.0.8 ([#493](https://github.com/juissi-t/in-game-messages/issues/493)) ([d51c539](https://github.com/juissi-t/in-game-messages/commit/d51c53990707b1056d396f008944ea2b24555ee6))
* **deps:** bump pylint from 4.0.8 to 4.0.9 ([#500](https://github.com/juissi-t/in-game-messages/issues/500)) ([0bf4aef](https://github.com/juissi-t/in-game-messages/commit/0bf4aef62ff3b2602c5a6ae63b5dad5496ae74f2))
* **deps:** bump pylint from 4.1.1 to 4.1.4 ([#511](https://github.com/juissi-t/in-game-messages/issues/511)) ([9a8c314](https://github.com/juissi-t/in-game-messages/commit/9a8c314bef93954aee2dfac89097f25f53033338))
* **deps:** bump pytest from 9.0.3 to 9.1.1 ([#492](https://github.com/juissi-t/in-game-messages/issues/492)) ([8589513](https://github.com/juissi-t/in-game-messages/commit/858951342259449fa15977659d6b94abf7fb1d28))
* **deps:** bump pytest from 9.1.1 to 9.2.0 ([#509](https://github.com/juissi-t/in-game-messages/issues/509)) ([00e612e](https://github.com/juissi-t/in-game-messages/commit/00e612e25a54f0ffad95e3d2bd038242fb9cb80f))
* **deps:** bump requests from 2.33.1 to 2.34.2 ([#501](https://github.com/juissi-t/in-game-messages/issues/501)) ([7184c6f](https://github.com/juissi-t/in-game-messages/commit/7184c6fe62a034afded3cffd3cbd2ce8bfaf4678))
* **deps:** bump setuptools ([#507](https://github.com/juissi-t/in-game-messages/issues/507)) ([1d6eb39](https://github.com/juissi-t/in-game-messages/commit/1d6eb39323ec271decb40e9414e9db7eea8797f7))
* **deps:** bump setuptools from 83.0.0 to 84.0.0 ([#494](https://github.com/juissi-t/in-game-messages/issues/494)) ([5c09bc2](https://github.com/juissi-t/in-game-messages/commit/5c09bc206a55e5cccf730abdef5a9c02e4e46e2e))
* **deps:** bump setuptools from 84.0.0 to 84.2.1 ([#503](https://github.com/juissi-t/in-game-messages/issues/503)) ([469c6a5](https://github.com/juissi-t/in-game-messages/commit/469c6a5a1d0a1249799d240b479f1f0f28457485))
* **deps:** bump slack-sdk from 3.42.0 to 3.44.0 ([#495](https://github.com/juissi-t/in-game-messages/issues/495)) ([30bf1e0](https://github.com/juissi-t/in-game-messages/commit/30bf1e076b6ca379609dc6eee645dac60ca7fc99))
* **deps:** bump slack-sdk from 3.44.1 to 3.45.0 ([#504](https://github.com/juissi-t/in-game-messages/issues/504)) ([bc96d91](https://github.com/juissi-t/in-game-messages/commit/bc96d9104320c0e65014c088a755783db44fc169))
* **deps:** bump slack-sdk from 3.46.0 to 3.48.0 ([#510](https://github.com/juissi-t/in-game-messages/issues/510)) ([9b8021f](https://github.com/juissi-t/in-game-messages/commit/9b8021f6255960f5d9c811f061ed343db5caceca))
* **deps:** bump typer from 0.26.8 to 0.29.3 ([#512](https://github.com/juissi-t/in-game-messages/issues/512)) ([adcc812](https://github.com/juissi-t/in-game-messages/commit/adcc8128acf4c4881fa7bd0007737ea253d0a79d))
* **deps:** bump types-requests from 2.33.0.20260712 to 2.33.0.20260906 ([#499](https://github.com/juissi-t/in-game-messages/issues/499)) ([01d7282](https://github.com/juissi-t/in-game-messages/commit/01d7282d4f465d12b26813393f993fe2cc4829b2))
* **deps:** bump types-requests from 2.33.0.20260906 to 2.33.0.20261006 ([#505](https://github.com/juissi-t/in-game-messages/issues/505)) ([7df3b53](https://github.com/juissi-t/in-game-messages/commit/7df3b53d6843c10524f469593ec99f5c1374d801))
* **deps:** bump wheel from 0.47.0 to 0.48.0 ([#491](https://github.com/juissi-t/in-game-messages/issues/491)) ([0b6800b](https://github.com/juissi-t/in-game-messages/commit/0b6800b697192d686c31c0806ca76c0fabe74cf3))

## [0.5.1](https://github.com/juissi-t/in-game-messages/compare/v0.5.0...v0.5.1) (2026-08-07)


### Bug Fixes

* **deps:** bump black from 25.1.0 to 25.9.0 ([#444](https://github.com/juissi-t/in-game-messages/issues/444)) ([c82e613](https://github.com/juissi-t/in-game-messages/commit/c82e613b9ae0169888cdbb2f7746ba9915fec7d9))
* **deps:** bump black from 25.12.0 to 26.1.0 ([#461](https://github.com/juissi-t/in-game-messages/issues/461)) ([fdedd1e](https://github.com/juissi-t/in-game-messages/commit/fdedd1e40ac3dba85b2de72ef113d4d25f637f37))
* **deps:** bump black from 25.9.0 to 25.11.0 ([#452](https://github.com/juissi-t/in-game-messages/issues/452)) ([13d3917](https://github.com/juissi-t/in-game-messages/commit/13d3917c180c6feb4e7cbae317fabcd5e6322f8f))
* **deps:** bump black from 26.1.0 to 26.3.1 ([#473](https://github.com/juissi-t/in-game-messages/issues/473)) ([845fbd8](https://github.com/juissi-t/in-game-messages/commit/845fbd85e81518114d58b1d0cf61f302bd12659f))
* **deps:** bump black from 26.3.1 to 26.5.1 ([#489](https://github.com/juissi-t/in-game-messages/issues/489)) ([6143c20](https://github.com/juissi-t/in-game-messages/commit/6143c20cbdbff0a4d091c4fdcf122020463106bb))
* **deps:** bump mypy from 1.18.1 to 1.18.2 ([#446](https://github.com/juissi-t/in-game-messages/issues/446)) ([a142476](https://github.com/juissi-t/in-game-messages/commit/a142476daac891326ec1f7454a6cb52a72cff21c))
* **deps:** bump mypy from 1.18.2 to 1.19.0 ([#456](https://github.com/juissi-t/in-game-messages/issues/456)) ([c69b8bd](https://github.com/juissi-t/in-game-messages/commit/c69b8bdc81f855bf3b3c66c24e2dd7d54536052a))
* **deps:** bump mypy from 1.19.0 to 1.19.1 ([#458](https://github.com/juissi-t/in-game-messages/issues/458)) ([dd227f8](https://github.com/juissi-t/in-game-messages/commit/dd227f840eb5dd70e042a344e5a12fafa46d74ca))
* **deps:** bump mypy from 1.19.1 to 1.20.0 ([#471](https://github.com/juissi-t/in-game-messages/issues/471)) ([a766ac3](https://github.com/juissi-t/in-game-messages/commit/a766ac3df3695a5fff0677cc042f8040e92f8814))
* **deps:** bump mypy from 1.20.0 to 1.20.2 ([#476](https://github.com/juissi-t/in-game-messages/issues/476)) ([53dc796](https://github.com/juissi-t/in-game-messages/commit/53dc796206d095d6a530dc2a909b75cdd4e3a8f9))
* **deps:** bump mypy from 1.20.2 to 2.1.0 ([#483](https://github.com/juissi-t/in-game-messages/issues/483)) ([9b85dcb](https://github.com/juissi-t/in-game-messages/commit/9b85dcb5a858a0bc2e1d55255413f2349022fdfd))
* **deps:** bump mypy from 2.1.0 to 2.3.0 ([#486](https://github.com/juissi-t/in-game-messages/issues/486)) ([5c369fb](https://github.com/juissi-t/in-game-messages/commit/5c369fbc612e201d1261ebd7996da695f34e38ad))
* **deps:** bump py-cord from 2.6.1 to 2.7.0 ([#457](https://github.com/juissi-t/in-game-messages/issues/457)) ([8a79dd7](https://github.com/juissi-t/in-game-messages/commit/8a79dd7aba128f0d592442720ba1e8ff4adbe8ae))
* **deps:** bump py-cord from 2.7.0 to 2.7.1 ([#468](https://github.com/juissi-t/in-game-messages/issues/468)) ([d6eb45d](https://github.com/juissi-t/in-game-messages/commit/d6eb45dfa5a41e83a97dee0537749dad9864abbd))
* **deps:** bump py-cord from 2.7.1 to 2.7.2 ([#480](https://github.com/juissi-t/in-game-messages/issues/480)) ([2859b75](https://github.com/juissi-t/in-game-messages/commit/2859b751d16f123e08cb44cf1e01c58288dd1627))
* **deps:** bump py-cord from 2.7.2 to 2.8.0 ([#482](https://github.com/juissi-t/in-game-messages/issues/482)) ([4b70263](https://github.com/juissi-t/in-game-messages/commit/4b7026346cab06ef1f3ab5dad622d5c4b3bef301))
* **deps:** bump py-cord from 2.8.0 to 2.8.1 ([#490](https://github.com/juissi-t/in-game-messages/issues/490)) ([0302ac6](https://github.com/juissi-t/in-game-messages/commit/0302ac61fe36329e4f64b10dac4f826b084e79f3))
* **deps:** bump pylint from 3.3.8 to 4.0.2 ([#449](https://github.com/juissi-t/in-game-messages/issues/449)) ([128c1c3](https://github.com/juissi-t/in-game-messages/commit/128c1c3b335b86750d1086efb772e6b9dce3431e))
* **deps:** bump pylint from 4.0.2 to 4.0.4 ([#453](https://github.com/juissi-t/in-game-messages/issues/453)) ([5d03967](https://github.com/juissi-t/in-game-messages/commit/5d03967c560e78bc1fadca537c7229cab5bebc77))
* **deps:** bump pylint from 4.0.4 to 4.0.5 ([#467](https://github.com/juissi-t/in-game-messages/issues/467)) ([4f8672d](https://github.com/juissi-t/in-game-messages/commit/4f8672d0874ccb3bb7ee2b5721ab05b56becd4af))
* **deps:** bump pytest from 8.4.2 to 9.0.1 ([#455](https://github.com/juissi-t/in-game-messages/issues/455)) ([2c523fe](https://github.com/juissi-t/in-game-messages/commit/2c523fe70b5764831b83642c4e05e40bf7f1ab96))
* **deps:** bump pytest from 9.0.2 to 9.0.3 ([#477](https://github.com/juissi-t/in-game-messages/issues/477)) ([b7f386d](https://github.com/juissi-t/in-game-messages/commit/b7f386d2e5312149a48781960a2a6813f8a5290f))
* **deps:** bump requests from 2.32.4 to 2.32.5 ([#447](https://github.com/juissi-t/in-game-messages/issues/447)) ([01eebf7](https://github.com/juissi-t/in-game-messages/commit/01eebf7ab519fb85b6545be2bd91c766d25e0cb1))
* **deps:** bump requests from 2.33.0 to 2.33.1 ([#474](https://github.com/juissi-t/in-game-messages/issues/474)) ([37ce861](https://github.com/juissi-t/in-game-messages/commit/37ce861bb82d2e4b117e2149582102628b0cd273))
* **deps:** bump requests in the pip group across 1 directory ([#470](https://github.com/juissi-t/in-game-messages/issues/470)) ([1ae04f9](https://github.com/juissi-t/in-game-messages/commit/1ae04f9f052839e0946fdb44cae5a5b151516ada))
* **deps:** bump setuptools from 80.10.2 to 82.0.0 ([#469](https://github.com/juissi-t/in-game-messages/issues/469)) ([4ce1a94](https://github.com/juissi-t/in-game-messages/commit/4ce1a94b18cf4bee96cd5154d390e7e6e3529693))
* **deps:** bump setuptools from 80.9.0 to 80.10.2 ([#462](https://github.com/juissi-t/in-game-messages/issues/462)) ([1d03402](https://github.com/juissi-t/in-game-messages/commit/1d034025990e4971bdae0f39a864650d3d8db1a1))
* **deps:** bump setuptools from 82.0.1 to 83.0.0 ([#488](https://github.com/juissi-t/in-game-messages/issues/488)) ([1dce9d6](https://github.com/juissi-t/in-game-messages/commit/1dce9d6762d28256b3991725512507a2b37ae0e0))
* **deps:** bump slack-sdk from 3.36.0 to 3.37.0 ([#451](https://github.com/juissi-t/in-game-messages/issues/451)) ([242f292](https://github.com/juissi-t/in-game-messages/commit/242f2924569049e37387c293b2c00e30b2bbf319))
* **deps:** bump slack-sdk from 3.37.0 to 3.39.0 ([#454](https://github.com/juissi-t/in-game-messages/issues/454)) ([e087df1](https://github.com/juissi-t/in-game-messages/commit/e087df156471a79ba51519b14d42525ad554744f))
* **deps:** bump slack-sdk from 3.39.0 to 3.40.1 ([#466](https://github.com/juissi-t/in-game-messages/issues/466)) ([ef4e058](https://github.com/juissi-t/in-game-messages/commit/ef4e0585a18e210077107b065d32b03fa65271eb))
* **deps:** bump slack-sdk from 3.40.1 to 3.41.0 ([#475](https://github.com/juissi-t/in-game-messages/issues/475)) ([cb54a3e](https://github.com/juissi-t/in-game-messages/commit/cb54a3ee2b05cb789028971af2a3fc07fa33fd35))
* **deps:** bump slack-sdk from 3.41.0 to 3.42.0 ([#485](https://github.com/juissi-t/in-game-messages/issues/485)) ([b386048](https://github.com/juissi-t/in-game-messages/commit/b386048e3a22a66b99c1c2c7883aaf24aa0950ad))
* **deps:** bump typer from 0.17.4 to 0.19.2 ([#445](https://github.com/juissi-t/in-game-messages/issues/445)) ([7d9e24a](https://github.com/juissi-t/in-game-messages/commit/7d9e24a6c105cb304cb2c25e8f70319b418d4a8e))
* **deps:** bump typer from 0.19.2 to 0.20.0 ([#450](https://github.com/juissi-t/in-game-messages/issues/450)) ([a34bc38](https://github.com/juissi-t/in-game-messages/commit/a34bc38905db7ba7f6aafe80b10e1bf4db37a949))
* **deps:** bump typer from 0.20.0 to 0.21.0 ([#459](https://github.com/juissi-t/in-game-messages/issues/459)) ([4cf421a](https://github.com/juissi-t/in-game-messages/commit/4cf421a0552131f300e79f14307414264d8d1f29))
* **deps:** bump typer from 0.21.1 to 0.24.1 ([#465](https://github.com/juissi-t/in-game-messages/issues/465)) ([27b9b97](https://github.com/juissi-t/in-game-messages/commit/27b9b9759a46cdd46c3ce51b3e781d99ee1c172e))
* **deps:** bump typer from 0.24.1 to 0.25.1 ([#478](https://github.com/juissi-t/in-game-messages/issues/478)) ([3d438b1](https://github.com/juissi-t/in-game-messages/commit/3d438b1120917d069c470aa77af04fe51b601960))
* **deps:** bump typer from 0.25.1 to 0.26.5 ([#481](https://github.com/juissi-t/in-game-messages/issues/481)) ([77b8dad](https://github.com/juissi-t/in-game-messages/commit/77b8dad0d7bf18a8967ac87d2e7f099e4ad03fc1))
* **deps:** bump types-requests from 2.32.4.20250913 to 2.32.4.20260107 ([#463](https://github.com/juissi-t/in-game-messages/issues/463)) ([65b9244](https://github.com/juissi-t/in-game-messages/commit/65b924485b57e5151b3d3a3f16f5a3b036149fb9))
* **deps:** bump types-requests from 2.32.4.20260107 to 2.33.0.20260327 ([#472](https://github.com/juissi-t/in-game-messages/issues/472)) ([32111a4](https://github.com/juissi-t/in-game-messages/commit/32111a4f1822443adf0a0520028bb40146c3bdf3))
* **deps:** bump types-requests from 2.33.0.20260408 to 2.33.0.20260518 ([#484](https://github.com/juissi-t/in-game-messages/issues/484)) ([751aaab](https://github.com/juissi-t/in-game-messages/commit/751aaab9eb0e13495779eb3726842e9c2786ca47))
* **deps:** bump types-requests from 2.33.0.20260518 to 2.33.0.20260712 ([#487](https://github.com/juissi-t/in-game-messages/issues/487)) ([5d55d7c](https://github.com/juissi-t/in-game-messages/commit/5d55d7c40b549e98553c130c1e34c577b3d477e1))
* **deps:** bump wheel from 0.45.1 to 0.46.3 ([#464](https://github.com/juissi-t/in-game-messages/issues/464)) ([752468d](https://github.com/juissi-t/in-game-messages/commit/752468d76b81a854d582aa86221ffa4275fa6ade))
* **deps:** bump wheel from 0.46.3 to 0.47.0 ([#479](https://github.com/juissi-t/in-game-messages/issues/479)) ([5c63052](https://github.com/juissi-t/in-game-messages/commit/5c63052d719de145638ffcb6a6050740166febfc))

## [0.5.0](https://github.com/juissi-t/in-game-messages/compare/v0.4.1...v0.5.0) (2025-09-18)


### Features

* Build both amd64 and arm64 linux images ([1d9fa49](https://github.com/juissi-t/in-game-messages/commit/1d9fa49a89eaf0188a24debb18b5f7c1ecb4fa71))


### Bug Fixes

* **deps:** bump black from 24.10.0 to 25.1.0 ([#410](https://github.com/juissi-t/in-game-messages/issues/410)) ([045ad95](https://github.com/juissi-t/in-game-messages/commit/045ad95c4786feed040bf3afa40c1d7523a55fcc))
* **deps:** bump flake8 from 7.1.1 to 7.1.2 ([#412](https://github.com/juissi-t/in-game-messages/issues/412)) ([d50dbf4](https://github.com/juissi-t/in-game-messages/commit/d50dbf4cccc06c5730c4e24d326eea396b4f33d8))
* **deps:** bump flake8 from 7.2.0 to 7.3.0 ([#428](https://github.com/juissi-t/in-game-messages/issues/428)) ([d4ad116](https://github.com/juissi-t/in-game-messages/commit/d4ad1168ea15f0a2b37186c7576515902de0d794))
* **deps:** bump mypy from 1.12.0 to 1.13.0 ([#392](https://github.com/juissi-t/in-game-messages/issues/392)) ([9d6db66](https://github.com/juissi-t/in-game-messages/commit/9d6db66eff5d4b667fcba7be879a9512a8d498d7))
* **deps:** bump mypy from 1.13.0 to 1.14.1 ([#404](https://github.com/juissi-t/in-game-messages/issues/404)) ([ab203b0](https://github.com/juissi-t/in-game-messages/commit/ab203b02ad952d0ebda3379426b7fd0fd219620b))
* **deps:** bump mypy from 1.14.1 to 1.15.0 ([#414](https://github.com/juissi-t/in-game-messages/issues/414)) ([b989c7b](https://github.com/juissi-t/in-game-messages/commit/b989c7bc25f5e067407df6d27d40efa710cd1e2b))
* **deps:** bump mypy from 1.15.0 to 1.16.0 ([#422](https://github.com/juissi-t/in-game-messages/issues/422)) ([9783575](https://github.com/juissi-t/in-game-messages/commit/978357576959da2e86007ad2412dfc8f4a94ba58))
* **deps:** bump mypy from 1.16.0 to 1.18.1 ([#440](https://github.com/juissi-t/in-game-messages/issues/440)) ([d9fc917](https://github.com/juissi-t/in-game-messages/commit/d9fc917f60585bf270f53934944a1aeeef2e2562))
* **deps:** bump pylint from 3.3.1 to 3.3.3 ([#406](https://github.com/juissi-t/in-game-messages/issues/406)) ([69f51f3](https://github.com/juissi-t/in-game-messages/commit/69f51f360d9dbabb856cd8377808069cf905b2c2))
* **deps:** bump pylint from 3.3.3 to 3.3.4 ([#409](https://github.com/juissi-t/in-game-messages/issues/409)) ([165d2a7](https://github.com/juissi-t/in-game-messages/commit/165d2a73f7cb91278c781e927257251f966a9275))
* **deps:** bump pylint from 3.3.6 to 3.3.7 ([#426](https://github.com/juissi-t/in-game-messages/issues/426)) ([aeaaa01](https://github.com/juissi-t/in-game-messages/commit/aeaaa01ac3388d821568fb3dfc4bf6e1c03ef1c6))
* **deps:** bump pylint from 3.3.7 to 3.3.8 ([#438](https://github.com/juissi-t/in-game-messages/issues/438)) ([97eee70](https://github.com/juissi-t/in-game-messages/commit/97eee708835c35c4d9b88ebe5acea4a4ecedc68a))
* **deps:** bump pytest from 8.3.3 to 8.3.4 ([#405](https://github.com/juissi-t/in-game-messages/issues/405)) ([8e4e34f](https://github.com/juissi-t/in-game-messages/commit/8e4e34fd68cac69247f8dcb92c7782e87b304b8c))
* **deps:** bump pytest from 8.3.4 to 8.3.5 ([#417](https://github.com/juissi-t/in-game-messages/issues/417)) ([cba62ec](https://github.com/juissi-t/in-game-messages/commit/cba62ec516dc6e9b59b98fa5abbf9422cacd34db))
* **deps:** bump pytest from 8.3.5 to 8.4.2 ([#441](https://github.com/juissi-t/in-game-messages/issues/441)) ([845e87c](https://github.com/juissi-t/in-game-messages/commit/845e87cea9fe0d8d02364056761558510d29ef83))
* **deps:** bump python from 3.13.0-slim-bullseye to 3.13.1-slim-bullseye ([#407](https://github.com/juissi-t/in-game-messages/issues/407)) ([e73e21a](https://github.com/juissi-t/in-game-messages/commit/e73e21aebaff310789d0ef834d1fad050f00f842))
* **deps:** bump python from 3.13.1-slim-bullseye to 3.13.2-slim-bullseye ([#411](https://github.com/juissi-t/in-game-messages/issues/411)) ([31c081a](https://github.com/juissi-t/in-game-messages/commit/31c081a5977d551a08f3756409df27da10e9d61a))
* **deps:** bump python from 3.13.2-slim-bullseye to 3.13.3-slim-bullseye ([#421](https://github.com/juissi-t/in-game-messages/issues/421)) ([8b2b02a](https://github.com/juissi-t/in-game-messages/commit/8b2b02a1c22493ab012bdbd3a218ac88f32b612a))
* **deps:** bump python from 3.13.3-slim-bullseye to 3.13.6-slim-bullseye ([#436](https://github.com/juissi-t/in-game-messages/issues/436)) ([e0b8702](https://github.com/juissi-t/in-game-messages/commit/e0b87027efc75e1cb849a00cf4a5581d90c0064b))
* **deps:** bump requests from 2.32.3 to 2.32.4 ([#427](https://github.com/juissi-t/in-game-messages/issues/427)) ([dd932a9](https://github.com/juissi-t/in-game-messages/commit/dd932a99afcf10a979aac61b2bb2c4dcbb41bd6b))
* **deps:** bump setuptools from 75.1.0 to 75.2.0 ([#389](https://github.com/juissi-t/in-game-messages/issues/389)) ([5f1b53f](https://github.com/juissi-t/in-game-messages/commit/5f1b53f35157fa93351c751e69c68742e15eaf7a))
* **deps:** bump setuptools from 75.2.0 to 75.3.0 ([#396](https://github.com/juissi-t/in-game-messages/issues/396)) ([2739e87](https://github.com/juissi-t/in-game-messages/commit/2739e87887593183f3ae3cce4c0a034c5f6a302e))
* **deps:** bump setuptools from 75.3.0 to 75.6.0 ([#400](https://github.com/juissi-t/in-game-messages/issues/400)) ([8a0704c](https://github.com/juissi-t/in-game-messages/commit/8a0704c552e87460c78cc8ce9567031c03baf9af))
* **deps:** bump setuptools from 75.6.0 to 75.8.0 ([#408](https://github.com/juissi-t/in-game-messages/issues/408)) ([82fb244](https://github.com/juissi-t/in-game-messages/commit/82fb2446bbf1ee7353e4a862cbf64a170feac41a))
* **deps:** bump setuptools from 75.8.0 to 78.1.0 ([#415](https://github.com/juissi-t/in-game-messages/issues/415)) ([02ecd28](https://github.com/juissi-t/in-game-messages/commit/02ecd28e3c63ce0ccc0e37b1d59b33330bf22e3b))
* **deps:** bump setuptools from 78.1.0 to 80.1.0 ([#420](https://github.com/juissi-t/in-game-messages/issues/420)) ([bfba9b4](https://github.com/juissi-t/in-game-messages/commit/bfba9b4921600f1a2b41a67ec3a528b258e4f610))
* **deps:** bump setuptools from 80.3.1 to 80.9.0 ([#425](https://github.com/juissi-t/in-game-messages/issues/425)) ([9be10ea](https://github.com/juissi-t/in-game-messages/commit/9be10ea23c4209096d9e55410f0904dc6af0b8c6))
* **deps:** bump slack-sdk from 3.33.1 to 3.33.2 ([#391](https://github.com/juissi-t/in-game-messages/issues/391)) ([0bd2d57](https://github.com/juissi-t/in-game-messages/commit/0bd2d57f59c006ae5f3922c57afbdc682daa802d))
* **deps:** bump slack-sdk from 3.33.2 to 3.33.3 ([#395](https://github.com/juissi-t/in-game-messages/issues/395)) ([2d12c6f](https://github.com/juissi-t/in-game-messages/commit/2d12c6f4144e54865948d08830681e7d64ac81b3))
* **deps:** bump slack-sdk from 3.33.3 to 3.34.0 ([#403](https://github.com/juissi-t/in-game-messages/issues/403)) ([dc96bc0](https://github.com/juissi-t/in-game-messages/commit/dc96bc026ebdde16b25d01fd0c7b0337021d7f37))
* **deps:** bump slack-sdk from 3.34.0 to 3.35.0 ([#416](https://github.com/juissi-t/in-game-messages/issues/416)) ([17489ef](https://github.com/juissi-t/in-game-messages/commit/17489ef215bfdb23aa0eeb079f88ccaf40c2ed5b))
* **deps:** bump slack-sdk from 3.35.0 to 3.36.0 ([#434](https://github.com/juissi-t/in-game-messages/issues/434)) ([fc8bb33](https://github.com/juissi-t/in-game-messages/commit/fc8bb3372a4a7f458a4b2ab08c6d3e4caf070400))
* **deps:** bump typer from 0.12.5 to 0.15.1 ([#401](https://github.com/juissi-t/in-game-messages/issues/401)) ([2551708](https://github.com/juissi-t/in-game-messages/commit/25517089495e67b81e54b897a9c6a84355550289))
* **deps:** bump typer from 0.15.1 to 0.15.2 ([#413](https://github.com/juissi-t/in-game-messages/issues/413)) ([69ca889](https://github.com/juissi-t/in-game-messages/commit/69ca889e5ed6ebfa780329dfc2b0e18caf4eab60))
* **deps:** bump typer from 0.15.2 to 0.15.3 ([#419](https://github.com/juissi-t/in-game-messages/issues/419)) ([e272ab1](https://github.com/juissi-t/in-game-messages/commit/e272ab19fcdb24bb294d4089e5c05b6ce53ea5c0))
* **deps:** bump typer from 0.15.3 to 0.16.0 ([#424](https://github.com/juissi-t/in-game-messages/issues/424)) ([b8c973d](https://github.com/juissi-t/in-game-messages/commit/b8c973d2cf3f34c88605dab155b1696dc53369a6))
* **deps:** bump typer from 0.16.0 to 0.17.4 ([#439](https://github.com/juissi-t/in-game-messages/issues/439)) ([bc71514](https://github.com/juissi-t/in-game-messages/commit/bc7151490347224780dc03f1efec23789a1f0bce))
* **deps:** bump types-requests from 2.32.0.20240914 to 2.32.0.20241016 ([#388](https://github.com/juissi-t/in-game-messages/issues/388)) ([aac23a5](https://github.com/juissi-t/in-game-messages/commit/aac23a514779831ee37a5a99eb52a7dde5a4b253))
* **deps:** bump types-requests from 2.32.0.20241016 to 2.32.0.20250328 ([#418](https://github.com/juissi-t/in-game-messages/issues/418)) ([bf09247](https://github.com/juissi-t/in-game-messages/commit/bf0924701f79de17597dbd8ea71cc21baca244b1))
* **deps:** bump types-requests from 2.32.0.20250328 to 2.32.0.20250515 ([#423](https://github.com/juissi-t/in-game-messages/issues/423)) ([cd1cfc2](https://github.com/juissi-t/in-game-messages/commit/cd1cfc24eec5c80ea645593e86b30263563032b7))
* **deps:** bump types-requests from 2.32.0.20250602 to 2.32.4.20250809 ([#435](https://github.com/juissi-t/in-game-messages/issues/435)) ([6ef5518](https://github.com/juissi-t/in-game-messages/commit/6ef551876ae56bdb61811e31c7634170ad383562))
* **deps:** bump wheel from 0.44.0 to 0.45.1 ([#397](https://github.com/juissi-t/in-game-messages/issues/397)) ([702cb9f](https://github.com/juissi-t/in-game-messages/commit/702cb9f3ab7c2c1d716dea450e35b96ef89dfac0))
* Disable cache in lint job ([d2e029a](https://github.com/juissi-t/in-game-messages/commit/d2e029aceae4f33c42672c754e584e2f93f4e495))

## [0.4.1](https://github.com/juissi-t/in-game-messages/compare/v0.4.0...v0.4.1) (2024-10-17)


### Bug Fixes

* Install audioop-lts package when using Python 3.13 ([#386](https://github.com/juissi-t/in-game-messages/issues/386)) ([d460f9e](https://github.com/juissi-t/in-game-messages/commit/d460f9e23d4aec1a465da54614ad5a9c7c853d82))

## [0.4.0](https://github.com/juissi-t/in-game-messages/compare/v0.3.9...v0.4.0) (2024-10-17)


### Features

* Python version upgrades ([#384](https://github.com/juissi-t/in-game-messages/issues/384)) ([693d790](https://github.com/juissi-t/in-game-messages/commit/693d7909be1dde41e37bbb2e77c42927d96a07ab))


### Bug Fixes

* **deps:** bump black from 23.10.1 to 23.11.0 ([#275](https://github.com/juissi-t/in-game-messages/issues/275)) ([eae0892](https://github.com/juissi-t/in-game-messages/commit/eae0892dd19dbcd28e9a250d3602666e8bb469b5))
* **deps:** bump black from 23.11.0 to 23.12.1 ([#287](https://github.com/juissi-t/in-game-messages/issues/287)) ([2178945](https://github.com/juissi-t/in-game-messages/commit/21789450376280dc7c03795da343a9a38244e7a5))
* **deps:** bump black from 23.12.1 to 24.1.1 ([#295](https://github.com/juissi-t/in-game-messages/issues/295)) ([13faad1](https://github.com/juissi-t/in-game-messages/commit/13faad1811efc0dff7bb9b90804779df8bf1bd19))
* **deps:** bump black from 23.7.0 to 23.9.1 ([#251](https://github.com/juissi-t/in-game-messages/issues/251)) ([f30c42f](https://github.com/juissi-t/in-game-messages/commit/f30c42f7eabd2b31e52e395649659b25ae4f810a))
* **deps:** bump black from 23.9.1 to 23.10.1 ([#271](https://github.com/juissi-t/in-game-messages/issues/271)) ([23d4d5e](https://github.com/juissi-t/in-game-messages/commit/23d4d5e1085ab1a5e967a5d3b2d4aef6154a1cc1))
* **deps:** bump black from 24.1.1 to 24.2.0 ([#300](https://github.com/juissi-t/in-game-messages/issues/300)) ([1b2eac8](https://github.com/juissi-t/in-game-messages/commit/1b2eac818ec40ecdba7be8b0dae93d8eb0602b66))
* **deps:** bump black from 24.2.0 to 24.3.0 ([#313](https://github.com/juissi-t/in-game-messages/issues/313)) ([b08c6b4](https://github.com/juissi-t/in-game-messages/commit/b08c6b438de3d47649039d8e25b3e90ffef35267))
* **deps:** bump black from 24.3.0 to 24.4.0 ([#320](https://github.com/juissi-t/in-game-messages/issues/320)) ([07f2b0c](https://github.com/juissi-t/in-game-messages/commit/07f2b0c48229ac453b495f0ce000314fbabaa1a6))
* **deps:** bump black from 24.4.0 to 24.4.2 ([#322](https://github.com/juissi-t/in-game-messages/issues/322)) ([eb482e3](https://github.com/juissi-t/in-game-messages/commit/eb482e31e41c94c381331e92b745fa8fa752f6c2))
* **deps:** bump black from 24.4.2 to 24.8.0 ([#360](https://github.com/juissi-t/in-game-messages/issues/360)) ([8591ddf](https://github.com/juissi-t/in-game-messages/commit/8591ddf2e7c65f3d9c010b5e7483bf865bf19757))
* **deps:** bump flake8 from 6.1.0 to 7.0.0 ([#290](https://github.com/juissi-t/in-game-messages/issues/290)) ([ab85ff5](https://github.com/juissi-t/in-game-messages/commit/ab85ff5b4ad95b49322ae1a8b846e031bc57d7d8))
* **deps:** bump flake8 from 7.0.0 to 7.1.0 ([#337](https://github.com/juissi-t/in-game-messages/issues/337)) ([a21f18f](https://github.com/juissi-t/in-game-messages/commit/a21f18f4d29b8b4bd39694d6616818ebf53102f1))
* **deps:** bump flake8 from 7.1.0 to 7.1.1 ([#359](https://github.com/juissi-t/in-game-messages/issues/359)) ([34cb57d](https://github.com/juissi-t/in-game-messages/commit/34cb57d2753c63f621e6c084bcd419cbe42a7bcc))
* **deps:** bump mypy from 1.10.0 to 1.11.0 ([#349](https://github.com/juissi-t/in-game-messages/issues/349)) ([26c3659](https://github.com/juissi-t/in-game-messages/commit/26c3659530974ab98726601bd8fbb59d2ebd464a))
* **deps:** bump mypy from 1.11.0 to 1.11.1 ([#358](https://github.com/juissi-t/in-game-messages/issues/358)) ([91f22d4](https://github.com/juissi-t/in-game-messages/commit/91f22d42548169ff4218a62dcfc899ebc226f7a8))
* **deps:** bump mypy from 1.11.1 to 1.11.2 ([#364](https://github.com/juissi-t/in-game-messages/issues/364)) ([de6c9b0](https://github.com/juissi-t/in-game-messages/commit/de6c9b0441636c00919575b5f35a13e678bd641d))
* **deps:** bump mypy from 1.11.2 to 1.12.0 ([#381](https://github.com/juissi-t/in-game-messages/issues/381)) ([20773dc](https://github.com/juissi-t/in-game-messages/commit/20773dceacb7c61535504380646eaac481e6ab9a))
* **deps:** bump mypy from 1.5.1 to 1.6.1 ([#268](https://github.com/juissi-t/in-game-messages/issues/268)) ([f882090](https://github.com/juissi-t/in-game-messages/commit/f882090385089081c30a43af6be3060d73ed5c53))
* **deps:** bump mypy from 1.6.1 to 1.7.0 ([#276](https://github.com/juissi-t/in-game-messages/issues/276)) ([4696ff3](https://github.com/juissi-t/in-game-messages/commit/4696ff3f5e9071e3f67b884ac49715c7eef13f74))
* **deps:** bump mypy from 1.7.0 to 1.7.1 ([#279](https://github.com/juissi-t/in-game-messages/issues/279)) ([c895492](https://github.com/juissi-t/in-game-messages/commit/c89549263cecfda625bed7f86eb6e80323159279))
* **deps:** bump mypy from 1.7.1 to 1.8.0 ([#288](https://github.com/juissi-t/in-game-messages/issues/288)) ([8596b59](https://github.com/juissi-t/in-game-messages/commit/8596b59bbf93ba61d1dcaaea5af6a2b205cbad2b))
* **deps:** bump mypy from 1.8.0 to 1.9.0 ([#309](https://github.com/juissi-t/in-game-messages/issues/309)) ([73055cc](https://github.com/juissi-t/in-game-messages/commit/73055ccec3723611eedb8eb05c1284268fdd6281))
* **deps:** bump mypy from 1.9.0 to 1.10.0 ([#323](https://github.com/juissi-t/in-game-messages/issues/323)) ([2197c1d](https://github.com/juissi-t/in-game-messages/commit/2197c1d714a1f100b784af5a41127b5af0d9e9eb))
* **deps:** bump py-cord from 2.4.1 to 2.5.0 ([#305](https://github.com/juissi-t/in-game-messages/issues/305)) ([1323fe4](https://github.com/juissi-t/in-game-messages/commit/1323fe4b139e43559df9a7f457c7608f6b2e2253))
* **deps:** bump py-cord from 2.5.0 to 2.6.0 ([#351](https://github.com/juissi-t/in-game-messages/issues/351)) ([b0d7c4c](https://github.com/juissi-t/in-game-messages/commit/b0d7c4c4bbe44c1662cf4dd36be83070c7691395))
* **deps:** bump pylint from 2.17.5 to 2.17.6 ([#257](https://github.com/juissi-t/in-game-messages/issues/257)) ([7f83055](https://github.com/juissi-t/in-game-messages/commit/7f830555b715e4b109242eacd430913f1cf6c10c))
* **deps:** bump pylint from 2.17.6 to 2.17.7 ([#260](https://github.com/juissi-t/in-game-messages/issues/260)) ([2567a83](https://github.com/juissi-t/in-game-messages/commit/2567a83d052fc657f3986332f5266ffef97cb139))
* **deps:** bump pylint from 2.17.7 to 3.0.1 ([#262](https://github.com/juissi-t/in-game-messages/issues/262)) ([420ce54](https://github.com/juissi-t/in-game-messages/commit/420ce54b5474a01e58fde46a7fc997163462ecab))
* **deps:** bump pylint from 3.0.1 to 3.0.2 ([#270](https://github.com/juissi-t/in-game-messages/issues/270)) ([6bb655c](https://github.com/juissi-t/in-game-messages/commit/6bb655cd6edadb86a1f3c2954511c8b8301906d8))
* **deps:** bump pylint from 3.0.2 to 3.0.3 ([#285](https://github.com/juissi-t/in-game-messages/issues/285)) ([66a3e0e](https://github.com/juissi-t/in-game-messages/commit/66a3e0ef9112062f4a0c86521e3e1f6c9887c435))
* **deps:** bump pylint from 3.0.3 to 3.1.0 ([#303](https://github.com/juissi-t/in-game-messages/issues/303)) ([234fe7e](https://github.com/juissi-t/in-game-messages/commit/234fe7e8255d0a5817349171e91025783c18224a))
* **deps:** bump pylint from 3.1.0 to 3.2.2 ([#327](https://github.com/juissi-t/in-game-messages/issues/327)) ([3853ee6](https://github.com/juissi-t/in-game-messages/commit/3853ee6c8d89dbedacccac3ae1c3bb3460dc6729))
* **deps:** bump pylint from 3.2.2 to 3.2.3 ([#336](https://github.com/juissi-t/in-game-messages/issues/336)) ([4f3df5f](https://github.com/juissi-t/in-game-messages/commit/4f3df5f170ec21eb5a1111dcc44457e47df42e0a))
* **deps:** bump pylint from 3.2.3 to 3.2.5 ([#342](https://github.com/juissi-t/in-game-messages/issues/342)) ([f6017ec](https://github.com/juissi-t/in-game-messages/commit/f6017ec376579dd7cdbc17cafb3e8e8d014aa281))
* **deps:** bump pylint from 3.2.5 to 3.2.6 ([#353](https://github.com/juissi-t/in-game-messages/issues/353)) ([f0d049a](https://github.com/juissi-t/in-game-messages/commit/f0d049a15280bc385d4dbe97a59442b4510764d0))
* **deps:** bump pylint from 3.2.6 to 3.2.7 ([#368](https://github.com/juissi-t/in-game-messages/issues/368)) ([0d01bcd](https://github.com/juissi-t/in-game-messages/commit/0d01bcdb8b84527b6f108e88048cf27e0730ee4f))
* **deps:** bump pytest from 7.4.0 to 7.4.1 ([#250](https://github.com/juissi-t/in-game-messages/issues/250)) ([1d27942](https://github.com/juissi-t/in-game-messages/commit/1d279427ef103a9143d7c293a72750e4177e8946))
* **deps:** bump pytest from 7.4.1 to 7.4.2 ([#253](https://github.com/juissi-t/in-game-messages/issues/253)) ([cfa521f](https://github.com/juissi-t/in-game-messages/commit/cfa521fde3d7e2b386208f1ecca4b251da170d20))
* **deps:** bump pytest from 7.4.2 to 7.4.3 ([#272](https://github.com/juissi-t/in-game-messages/issues/272)) ([ce7dd60](https://github.com/juissi-t/in-game-messages/commit/ce7dd60dda8ccba431117c9e27ad26e607056062))
* **deps:** bump pytest from 7.4.3 to 7.4.4 ([#289](https://github.com/juissi-t/in-game-messages/issues/289)) ([b3f89ae](https://github.com/juissi-t/in-game-messages/commit/b3f89aefc520372f94d49f457d920177ec08dfdf))
* **deps:** bump pytest from 7.4.4 to 8.0.0 ([#293](https://github.com/juissi-t/in-game-messages/issues/293)) ([950fcc6](https://github.com/juissi-t/in-game-messages/commit/950fcc65cfe91286950400d8c76df47093ab23e6))
* **deps:** bump pytest from 8.0.0 to 8.0.2 ([#304](https://github.com/juissi-t/in-game-messages/issues/304)) ([a90e365](https://github.com/juissi-t/in-game-messages/commit/a90e365d8b1318fb8cf6197fda4e7b695556768c))
* **deps:** bump pytest from 8.0.2 to 8.1.1 ([#308](https://github.com/juissi-t/in-game-messages/issues/308)) ([2563148](https://github.com/juissi-t/in-game-messages/commit/25631488d35e3b97c43a0b066e9a4d20a27ddf8f))
* **deps:** bump pytest from 8.1.1 to 8.2.0 ([#324](https://github.com/juissi-t/in-game-messages/issues/324)) ([3edd7a1](https://github.com/juissi-t/in-game-messages/commit/3edd7a14927281dc3090a7a2ff18cacf0e4d21d7))
* **deps:** bump pytest from 8.2.0 to 8.2.1 ([#326](https://github.com/juissi-t/in-game-messages/issues/326)) ([216619d](https://github.com/juissi-t/in-game-messages/commit/216619d8c9dfd9bd9e7b2629441b96da862b7185))
* **deps:** bump pytest from 8.2.1 to 8.2.2 ([#335](https://github.com/juissi-t/in-game-messages/issues/335)) ([ff1f242](https://github.com/juissi-t/in-game-messages/commit/ff1f2429072b30b26efb718f0544c61cfc000a3d))
* **deps:** bump pytest from 8.2.2 to 8.3.1 ([#352](https://github.com/juissi-t/in-game-messages/issues/352)) ([9e2926f](https://github.com/juissi-t/in-game-messages/commit/9e2926fc0d3d800b4b73d1489cd03d603ca78c58))
* **deps:** bump pytest from 8.3.1 to 8.3.2 ([#355](https://github.com/juissi-t/in-game-messages/issues/355)) ([6ff1bde](https://github.com/juissi-t/in-game-messages/commit/6ff1bdee36d4ca8f05441c9fe0bbd897b9f12d4d))
* **deps:** bump pytest from 8.3.2 to 8.3.3 ([#374](https://github.com/juissi-t/in-game-messages/issues/374)) ([ed43b22](https://github.com/juissi-t/in-game-messages/commit/ed43b2291f131229d163a1ecb2c020cb6e7cfcbe))
* **deps:** bump python from 3.11.4-slim-bullseye to 3.11.5-slim-bullseye ([#247](https://github.com/juissi-t/in-game-messages/issues/247)) ([dd07bb1](https://github.com/juissi-t/in-game-messages/commit/dd07bb1fef6d842ac40fdd111eb8424966e8cf7e))
* **deps:** bump python from 3.11.5-slim-bullseye to 3.12.0-slim-bullseye ([#261](https://github.com/juissi-t/in-game-messages/issues/261)) ([5e069e7](https://github.com/juissi-t/in-game-messages/commit/5e069e7c5d9f788e22a073b062c8c24978fe8305))
* **deps:** bump python from 3.12.0-slim-bullseye to 3.12.1-slim-bullseye ([#283](https://github.com/juissi-t/in-game-messages/issues/283)) ([16a1fcb](https://github.com/juissi-t/in-game-messages/commit/16a1fcb98ce92df3f8225136f7f715d6913d02b1))
* **deps:** bump python from 3.12.1-slim-bullseye to 3.12.2-slim-bullseye ([#296](https://github.com/juissi-t/in-game-messages/issues/296)) ([492117b](https://github.com/juissi-t/in-game-messages/commit/492117b30f16ea588e1048960308994bccf92e47))
* **deps:** bump python from 3.12.2-slim-bullseye to 3.12.3-slim-bullseye ([#318](https://github.com/juissi-t/in-game-messages/issues/318)) ([e0bd3b5](https://github.com/juissi-t/in-game-messages/commit/e0bd3b5e683dce9f70294da2c6d48736db2c458a))
* **deps:** bump python from 3.12.3-slim-bullseye to 3.12.4-slim-bullseye ([#334](https://github.com/juissi-t/in-game-messages/issues/334)) ([6861f4a](https://github.com/juissi-t/in-game-messages/commit/6861f4aef4a9fbafc10143a14539d5fc848b83ab))
* **deps:** bump python from 3.12.4-slim-bullseye to 3.12.5-slim-bullseye ([#361](https://github.com/juissi-t/in-game-messages/issues/361)) ([36563d5](https://github.com/juissi-t/in-game-messages/commit/36563d5cb9e885f8de4379a087002fa83021ba0b))
* **deps:** bump python from 3.12.5-slim-bullseye to 3.12.6-slim-bullseye ([#372](https://github.com/juissi-t/in-game-messages/issues/372)) ([4cb84cf](https://github.com/juissi-t/in-game-messages/commit/4cb84cfb763f6fa6eff14abad43f45a9cb765ba2))
* **deps:** bump python from 3.12.6-slim-bullseye to 3.12.7-slim-bullseye ([#380](https://github.com/juissi-t/in-game-messages/issues/380)) ([8c41f9e](https://github.com/juissi-t/in-game-messages/commit/8c41f9eb30c73a135efc202ef962e7fd95463a4b))
* **deps:** bump requests from 2.32.2 to 2.32.3 ([#332](https://github.com/juissi-t/in-game-messages/issues/332)) ([e2bcd89](https://github.com/juissi-t/in-game-messages/commit/e2bcd895d67881223d5f1033e7935883712c2818))
* **deps:** bump setuptools from 68.1.2 to 68.2.2 ([#254](https://github.com/juissi-t/in-game-messages/issues/254)) ([355bbd0](https://github.com/juissi-t/in-game-messages/commit/355bbd07ab1e2251e88800bf339b753f1310c1d3))
* **deps:** bump setuptools from 68.2.2 to 69.0.2 ([#278](https://github.com/juissi-t/in-game-messages/issues/278)) ([7fd5f65](https://github.com/juissi-t/in-game-messages/commit/7fd5f65f3353bb24b0195ec7c56cef172ce1be9f))
* **deps:** bump setuptools from 69.0.2 to 69.0.3 ([#286](https://github.com/juissi-t/in-game-messages/issues/286)) ([33b5153](https://github.com/juissi-t/in-game-messages/commit/33b5153bebd91ac06800ea27106f55e40963a5ad))
* **deps:** bump setuptools from 69.0.3 to 69.1.0 ([#297](https://github.com/juissi-t/in-game-messages/issues/297)) ([0d051d7](https://github.com/juissi-t/in-game-messages/commit/0d051d7a77166bbbd3b834e02269acc4efe0e7c5))
* **deps:** bump setuptools from 69.1.0 to 69.1.1 ([#302](https://github.com/juissi-t/in-game-messages/issues/302)) ([7484f46](https://github.com/juissi-t/in-game-messages/commit/7484f4611e0a0f37b53d2f1f0813dd86ce9cc276))
* **deps:** bump setuptools from 69.1.1 to 69.2.0 ([#311](https://github.com/juissi-t/in-game-messages/issues/311)) ([005504b](https://github.com/juissi-t/in-game-messages/commit/005504b9c1b6342deda8041d707572447dbb6171))
* **deps:** bump setuptools from 69.2.0 to 69.5.1 ([#319](https://github.com/juissi-t/in-game-messages/issues/319)) ([e07accb](https://github.com/juissi-t/in-game-messages/commit/e07accb66368de82bf6e982ca6479ed40ad09932))
* **deps:** bump setuptools from 69.5.1 to 70.0.0 ([#331](https://github.com/juissi-t/in-game-messages/issues/331)) ([d1dcbd2](https://github.com/juissi-t/in-game-messages/commit/d1dcbd2dbc041d621baf20090c205a3914edd760))
* **deps:** bump setuptools from 70.0.0 to 71.1.0 ([#350](https://github.com/juissi-t/in-game-messages/issues/350)) ([5f2e95a](https://github.com/juissi-t/in-game-messages/commit/5f2e95ae710b17ebe8ef0421691f26b6909f2d50))
* **deps:** bump setuptools from 71.1.0 to 72.0.0 ([#354](https://github.com/juissi-t/in-game-messages/issues/354)) ([cf815c1](https://github.com/juissi-t/in-game-messages/commit/cf815c14df5df2a4d599e5c809c5ec1e5bbdddc5))
* **deps:** bump setuptools from 72.0.0 to 72.1.0 ([#356](https://github.com/juissi-t/in-game-messages/issues/356)) ([535703c](https://github.com/juissi-t/in-game-messages/commit/535703c9f6793fb651c02eaf2dddf6897b01a785))
* **deps:** bump setuptools from 72.1.0 to 72.2.0 ([#362](https://github.com/juissi-t/in-game-messages/issues/362)) ([fdad977](https://github.com/juissi-t/in-game-messages/commit/fdad977686051982ddfea1f6b7288d1e9ed91ab4))
* **deps:** bump setuptools from 72.2.0 to 73.0.1 ([#365](https://github.com/juissi-t/in-game-messages/issues/365)) ([77d1a3d](https://github.com/juissi-t/in-game-messages/commit/77d1a3da33e749a3a14486724fffcba84303c719))
* **deps:** bump setuptools from 73.0.1 to 74.0.0 ([#367](https://github.com/juissi-t/in-game-messages/issues/367)) ([0e87318](https://github.com/juissi-t/in-game-messages/commit/0e873187ffa94c4338cde2e67c652d52248a8458))
* **deps:** bump setuptools from 74.0.0 to 74.1.2 ([#371](https://github.com/juissi-t/in-game-messages/issues/371)) ([64d644f](https://github.com/juissi-t/in-game-messages/commit/64d644f8c092fe8a360cfb752f65d53c6851027e))
* **deps:** bump setuptools from 74.1.2 to 75.1.0 ([#373](https://github.com/juissi-t/in-game-messages/issues/373)) ([995fd14](https://github.com/juissi-t/in-game-messages/commit/995fd14fd918efbcdf44c515be793f3f997ab094))
* **deps:** bump shellingham from 1.5.3 to 1.5.4 ([#274](https://github.com/juissi-t/in-game-messages/issues/274)) ([cda84f5](https://github.com/juissi-t/in-game-messages/commit/cda84f5ab4727538dd105e19b051ef2f808545d0))
* **deps:** bump slack-sdk from 3.21.3 to 3.22.0 ([#255](https://github.com/juissi-t/in-game-messages/issues/255)) ([d26f148](https://github.com/juissi-t/in-game-messages/commit/d26f148124ab7ef2121d4a3a7c59f81e6eee5261))
* **deps:** bump slack-sdk from 3.22.0 to 3.23.0 ([#264](https://github.com/juissi-t/in-game-messages/issues/264)) ([d3b8e82](https://github.com/juissi-t/in-game-messages/commit/d3b8e82a886ddb77e96e68268cb6c14c7c077fa8))
* **deps:** bump slack-sdk from 3.23.0 to 3.24.0 ([#277](https://github.com/juissi-t/in-game-messages/issues/277)) ([da1e671](https://github.com/juissi-t/in-game-messages/commit/da1e671dbac5d11584cca55de5366a301f090b81))
* **deps:** bump slack-sdk from 3.24.0 to 3.26.0 ([#280](https://github.com/juissi-t/in-game-messages/issues/280)) ([1b9942e](https://github.com/juissi-t/in-game-messages/commit/1b9942e119c10465532dcee2c72f64b648d15e05))
* **deps:** bump slack-sdk from 3.26.0 to 3.26.1 ([#282](https://github.com/juissi-t/in-game-messages/issues/282)) ([c8ff40f](https://github.com/juissi-t/in-game-messages/commit/c8ff40f9f4efc21430f1b84ea640896f3bd7bf40))
* **deps:** bump slack-sdk from 3.26.1 to 3.26.2 ([#292](https://github.com/juissi-t/in-game-messages/issues/292)) ([feaa2ab](https://github.com/juissi-t/in-game-messages/commit/feaa2ab6b75c7b106dc028caf739ed1a55a43498))
* **deps:** bump slack-sdk from 3.26.2 to 3.27.0 ([#299](https://github.com/juissi-t/in-game-messages/issues/299)) ([daeb2a5](https://github.com/juissi-t/in-game-messages/commit/daeb2a5fb40b669cfd316a713da43bc15c3403d9))
* **deps:** bump slack-sdk from 3.27.0 to 3.27.1 ([#306](https://github.com/juissi-t/in-game-messages/issues/306)) ([50ceea5](https://github.com/juissi-t/in-game-messages/commit/50ceea5cea4335f273693a98d694ea6c27bea837))
* **deps:** bump slack-sdk from 3.27.1 to 3.27.2 ([#325](https://github.com/juissi-t/in-game-messages/issues/325)) ([1924add](https://github.com/juissi-t/in-game-messages/commit/1924add4d8266d00e78bb30906d9705887ca1754))
* **deps:** bump slack-sdk from 3.27.2 to 3.29.0 ([#338](https://github.com/juissi-t/in-game-messages/issues/338)) ([fbd75cb](https://github.com/juissi-t/in-game-messages/commit/fbd75cb44c00c2ea025558833a40b5b024acac14))
* **deps:** bump slack-sdk from 3.29.0 to 3.31.0 ([#346](https://github.com/juissi-t/in-game-messages/issues/346)) ([bf59a59](https://github.com/juissi-t/in-game-messages/commit/bf59a596361e25805ac317895551c68b9c40f3b0))
* **deps:** bump slack-sdk from 3.31.0 to 3.32.0 ([#369](https://github.com/juissi-t/in-game-messages/issues/369)) ([fd6990e](https://github.com/juissi-t/in-game-messages/commit/fd6990edb4068061a172f20a9157618d4822d6b9))
* **deps:** bump slack-sdk from 3.32.0 to 3.33.1 ([#377](https://github.com/juissi-t/in-game-messages/issues/377)) ([823b83a](https://github.com/juissi-t/in-game-messages/commit/823b83aae6694ff73eec3e2f083fd9e207012e19))
* **deps:** bump typer from 0.10.0 to 0.12.0 ([#315](https://github.com/juissi-t/in-game-messages/issues/315)) ([cc64d7e](https://github.com/juissi-t/in-game-messages/commit/cc64d7e2fe87c728f6a57353d1580c026c1ec8e5))
* **deps:** bump typer from 0.12.0 to 0.12.1 ([#316](https://github.com/juissi-t/in-game-messages/issues/316)) ([d123e93](https://github.com/juissi-t/in-game-messages/commit/d123e93bfacd65da0dd1dc71f10c8e95f3e65b97))
* **deps:** bump typer from 0.12.1 to 0.12.3 ([#321](https://github.com/juissi-t/in-game-messages/issues/321)) ([bed8061](https://github.com/juissi-t/in-game-messages/commit/bed8061d8d0672367200d3de67e401d24a5a1714))
* **deps:** bump typer from 0.12.3 to 0.12.4 ([#363](https://github.com/juissi-t/in-game-messages/issues/363)) ([4f422cc](https://github.com/juissi-t/in-game-messages/commit/4f422ccabc8bf206532662f3ed5e646c46a8942f))
* **deps:** bump typer from 0.12.4 to 0.12.5 ([#366](https://github.com/juissi-t/in-game-messages/issues/366)) ([b5ef16a](https://github.com/juissi-t/in-game-messages/commit/b5ef16aa72ede357e49d0e2231af73a1c964c14c))
* **deps:** bump typer from 0.9.0 to 0.10.0 ([#314](https://github.com/juissi-t/in-game-messages/issues/314)) ([b2e6bc2](https://github.com/juissi-t/in-game-messages/commit/b2e6bc27342e2ae3332fcc843477edde031248db))
* **deps:** bump types-requests from 2.31.0.10 to 2.31.0.20240106 ([#291](https://github.com/juissi-t/in-game-messages/issues/291)) ([72597d4](https://github.com/juissi-t/in-game-messages/commit/72597d496d199ddc2f6d341893ae0839abed4c3f))
* **deps:** bump types-requests from 2.31.0.2 to 2.31.0.5 ([#258](https://github.com/juissi-t/in-game-messages/issues/258)) ([5b930e3](https://github.com/juissi-t/in-game-messages/commit/5b930e30cd125110ada873b01b103abc728b4c98))
* **deps:** bump types-requests from 2.31.0.20240106 to 2.31.0.20240125 ([#294](https://github.com/juissi-t/in-game-messages/issues/294)) ([b9eae05](https://github.com/juissi-t/in-game-messages/commit/b9eae05c338136b447e431e59f8b272c6f94dc4d))
* **deps:** bump types-requests from 2.31.0.20240125 to 2.31.0.20240218 ([#298](https://github.com/juissi-t/in-game-messages/issues/298)) ([2ae958c](https://github.com/juissi-t/in-game-messages/commit/2ae958c8a7adb6d13a3717010df37a2711f51190))
* **deps:** bump types-requests from 2.31.0.20240218 to 2.31.0.20240311 ([#310](https://github.com/juissi-t/in-game-messages/issues/310)) ([05178ce](https://github.com/juissi-t/in-game-messages/commit/05178ce491ed71bad84a6e4ca6a93576adbce89d))
* **deps:** bump types-requests from 2.31.0.20240311 to 2.31.0.20240406 ([#317](https://github.com/juissi-t/in-game-messages/issues/317)) ([f715ae7](https://github.com/juissi-t/in-game-messages/commit/f715ae7f91ab2248a5bf993325b48436044a625f))
* **deps:** bump types-requests from 2.31.0.20240406 to 2.32.0.20240523 ([#330](https://github.com/juissi-t/in-game-messages/issues/330)) ([089691f](https://github.com/juissi-t/in-game-messages/commit/089691f7f769dba724584e9ec8ed8fd4c532f325))
* **deps:** bump types-requests from 2.31.0.5 to 2.31.0.7 ([#259](https://github.com/juissi-t/in-game-messages/issues/259)) ([3b11edf](https://github.com/juissi-t/in-game-messages/commit/3b11edf585e4e01513db12828e7ebdec860077bd))
* **deps:** bump types-requests from 2.31.0.7 to 2.31.0.8 ([#263](https://github.com/juissi-t/in-game-messages/issues/263)) ([8d972a6](https://github.com/juissi-t/in-game-messages/commit/8d972a6915c693017535761a60ec7ddd7f9f4881))
* **deps:** bump types-requests from 2.31.0.8 to 2.31.0.10 ([#267](https://github.com/juissi-t/in-game-messages/issues/267)) ([0027276](https://github.com/juissi-t/in-game-messages/commit/00272765773c0618a60d581c3fc1a2aaf5fdca8c))
* **deps:** bump types-requests from 2.32.0.20240523 to 2.32.0.20240602 ([#333](https://github.com/juissi-t/in-game-messages/issues/333)) ([70a0d7b](https://github.com/juissi-t/in-game-messages/commit/70a0d7bbd8fa21293f464f9576abe2ecd74db658))
* **deps:** bump types-requests from 2.32.0.20240602 to 2.32.0.20240712 ([#348](https://github.com/juissi-t/in-game-messages/issues/348)) ([e8538eb](https://github.com/juissi-t/in-game-messages/commit/e8538eb7982d864d3eeb7171878ebd729b304d7b))
* **deps:** bump types-requests from 2.32.0.20240712 to 2.32.0.20240907 ([#370](https://github.com/juissi-t/in-game-messages/issues/370)) ([c0b0680](https://github.com/juissi-t/in-game-messages/commit/c0b0680685eba19de60cadae78315afce01cf0cb))
* **deps:** bump wheel from 0.41.1 to 0.41.2 ([#248](https://github.com/juissi-t/in-game-messages/issues/248)) ([f99a813](https://github.com/juissi-t/in-game-messages/commit/f99a8130390e75b125028519016a442b37ea6811))
* **deps:** bump wheel from 0.41.2 to 0.41.3 ([#273](https://github.com/juissi-t/in-game-messages/issues/273)) ([1b26221](https://github.com/juissi-t/in-game-messages/commit/1b2622191bc440d65f16ca3a80f9778b1d4d7c2a))
* **deps:** bump wheel from 0.41.3 to 0.42.0 ([#281](https://github.com/juissi-t/in-game-messages/issues/281)) ([fb179d1](https://github.com/juissi-t/in-game-messages/commit/fb179d1ca2c32318ee06e8295de140ffad2876b9))
* **deps:** bump wheel from 0.42.0 to 0.43.0 ([#312](https://github.com/juissi-t/in-game-messages/issues/312)) ([57d2ac6](https://github.com/juissi-t/in-game-messages/commit/57d2ac636dc9ec35299941209ec6148f598edd61))
* **deps:** bump wheel from 0.43.0 to 0.44.0 ([#357](https://github.com/juissi-t/in-game-messages/issues/357)) ([20feaa6](https://github.com/juissi-t/in-game-messages/commit/20feaa6eb034b59b4f91276ebce774bf6193f49d))

## [0.3.9](https://github.com/juissi-t/in-game-messages/compare/v0.3.8...v0.3.9) (2023-08-22)


### Bug Fixes

* **deps:** bump black from 23.3.0 to 23.7.0 ([#237](https://github.com/juissi-t/in-game-messages/issues/237)) ([733bb01](https://github.com/juissi-t/in-game-messages/commit/733bb019529382de51bb27f5089bbac8b56168a7))
* **deps:** bump flake8 from 6.0.0 to 6.1.0 ([#240](https://github.com/juissi-t/in-game-messages/issues/240)) ([eb68b2e](https://github.com/juissi-t/in-game-messages/commit/eb68b2ef5878c1b6a061b54530ee9848470414d1))
* **deps:** bump mypy from 1.3.0 to 1.4.1 ([#234](https://github.com/juissi-t/in-game-messages/issues/234)) ([8b2ef1e](https://github.com/juissi-t/in-game-messages/commit/8b2ef1ef59a3008f0d1224b9833f4f8eef7b2800))
* **deps:** bump mypy from 1.4.1 to 1.5.0 ([#243](https://github.com/juissi-t/in-game-messages/issues/243)) ([becd35c](https://github.com/juissi-t/in-game-messages/commit/becd35c48faf53f3a987417753b6a2d505ad800e))
* **deps:** bump mypy from 1.5.0 to 1.5.1 ([#245](https://github.com/juissi-t/in-game-messages/issues/245)) ([69da487](https://github.com/juissi-t/in-game-messages/commit/69da4875b499311a7810ccaad946ae390ffaab7d))
* **deps:** bump pylint from 2.17.4 to 2.17.5 ([#241](https://github.com/juissi-t/in-game-messages/issues/241)) ([e083aca](https://github.com/juissi-t/in-game-messages/commit/e083aca9adaa644fffa2f3bdeba9f1d5f69644e6))
* **deps:** bump pytest from 7.3.1 to 7.3.2 ([#231](https://github.com/juissi-t/in-game-messages/issues/231)) ([dbac4e1](https://github.com/juissi-t/in-game-messages/commit/dbac4e1bfa27dc863a57519b8a49a9a6c8566973))
* **deps:** bump pytest from 7.3.2 to 7.4.0 ([#235](https://github.com/juissi-t/in-game-messages/issues/235)) ([1eaf3ff](https://github.com/juissi-t/in-game-messages/commit/1eaf3ff3f05ad985d1cedc4cdfbf279f9650961d))
* **deps:** bump python from 3.11.3-slim-bullseye to 3.11.4-slim-bullseye ([#232](https://github.com/juissi-t/in-game-messages/issues/232)) ([01f65ec](https://github.com/juissi-t/in-game-messages/commit/01f65ecbb869eb3e853f34b61152eddbea675e83))
* **deps:** bump setuptools from 67.8.0 to 68.0.0 ([#236](https://github.com/juissi-t/in-game-messages/issues/236)) ([e50a45d](https://github.com/juissi-t/in-game-messages/commit/e50a45dc50640b6266ec0669e9a97bb99cacc025))
* **deps:** bump setuptools from 68.0.0 to 68.1.2 ([#244](https://github.com/juissi-t/in-game-messages/issues/244)) ([c6312bc](https://github.com/juissi-t/in-game-messages/commit/c6312bcfdd29ff5f128c1b9ada83c424c8ffc402))
* **deps:** bump shellingham from 1.5.1 to 1.5.3 ([#246](https://github.com/juissi-t/in-game-messages/issues/246)) ([d49e180](https://github.com/juissi-t/in-game-messages/commit/d49e180c95f6c51e3720e28ce0258c1163a2eb3d))
* **deps:** bump types-requests from 2.31.0.1 to 2.31.0.2 ([#238](https://github.com/juissi-t/in-game-messages/issues/238)) ([96c5bf5](https://github.com/juissi-t/in-game-messages/commit/96c5bf5bb51cf490bada16fd1d546cc9e5317fc4))
* **deps:** bump wheel from 0.40.0 to 0.41.0 ([#239](https://github.com/juissi-t/in-game-messages/issues/239)) ([de72f73](https://github.com/juissi-t/in-game-messages/commit/de72f73c18d4ca97d66e97c2fdc708f5bcd92c2b))
* **deps:** bump wheel from 0.41.0 to 0.41.1 ([#242](https://github.com/juissi-t/in-game-messages/issues/242)) ([869b6ca](https://github.com/juissi-t/in-game-messages/commit/869b6cad1b81b8ce7722407424ab58f8b7a04bd0))

## [0.3.8](https://github.com/juissi-t/in-game-messages/compare/v0.3.7...v0.3.8) (2023-06-01)


### Bug Fixes

* **deps:** bump mypy from 1.2.0 to 1.3.0 ([#227](https://github.com/juissi-t/in-game-messages/issues/227)) ([7c8ac2d](https://github.com/juissi-t/in-game-messages/commit/7c8ac2dffd8da1dc04a06a1a5c4ad4df3d7faa75))
* **deps:** bump pylint from 2.17.3 to 2.17.4 ([#223](https://github.com/juissi-t/in-game-messages/issues/223)) ([de856d9](https://github.com/juissi-t/in-game-messages/commit/de856d95dc285efe509ccbaf869efd06f6ae5a48))
* **deps:** bump requests from 2.28.2 to 2.30.0 ([#225](https://github.com/juissi-t/in-game-messages/issues/225)) ([13e934d](https://github.com/juissi-t/in-game-messages/commit/13e934d84e334cd0c8b931321d10aa0d97e7608c))
* **deps:** bump requests from 2.30.0 to 2.31.0 ([#229](https://github.com/juissi-t/in-game-messages/issues/229)) ([d001a22](https://github.com/juissi-t/in-game-messages/commit/d001a22c9b86315ea8451d8307e580148a061e10))
* **deps:** bump setuptools from 67.7.2 to 67.8.0 ([#228](https://github.com/juissi-t/in-game-messages/issues/228)) ([83e684a](https://github.com/juissi-t/in-game-messages/commit/83e684a75daf1f3926304a678203c0aeeec3ca65))
* **deps:** bump types-requests from 2.29.0.0 to 2.30.0.0 ([#224](https://github.com/juissi-t/in-game-messages/issues/224)) ([76b23b2](https://github.com/juissi-t/in-game-messages/commit/76b23b2d6967eba44dce8306e182863534fbefb5))
* **deps:** bump types-requests from 2.30.0.0 to 2.31.0.1 ([#230](https://github.com/juissi-t/in-game-messages/issues/230)) ([3343acd](https://github.com/juissi-t/in-game-messages/commit/3343acd8adaab5c1e9b3b2d7bd21dcd6bc869d34))

## [0.3.7](https://github.com/juissi-t/in-game-messages/compare/v0.3.6...v0.3.7) (2023-05-03)


### Bug Fixes

* **deps:** bump pylint from 2.17.2 to 2.17.3 ([#221](https://github.com/juissi-t/in-game-messages/issues/221)) ([7727791](https://github.com/juissi-t/in-game-messages/commit/772779137c1056b46632c4851d13b46fec45bcca))
* **deps:** bump setuptools from 67.6.1 to 67.7.2 ([#216](https://github.com/juissi-t/in-game-messages/issues/216)) ([7d1de56](https://github.com/juissi-t/in-game-messages/commit/7d1de562c46777d3bd97cf1d403e11ac75b63411))
* **deps:** bump slack-sdk from 3.21.1 to 3.21.2 ([#215](https://github.com/juissi-t/in-game-messages/issues/215)) ([ea3476a](https://github.com/juissi-t/in-game-messages/commit/ea3476a07ddcc4d31f17092debd53bc80f12ab4d))
* **deps:** bump slack-sdk from 3.21.2 to 3.21.3 ([#218](https://github.com/juissi-t/in-game-messages/issues/218)) ([e4a40ca](https://github.com/juissi-t/in-game-messages/commit/e4a40cad7b950a1732218b1d9c27968afe29ec0d))
* **deps:** bump typer from 0.7.0 to 0.9.0 ([#222](https://github.com/juissi-t/in-game-messages/issues/222)) ([c595a77](https://github.com/juissi-t/in-game-messages/commit/c595a7712e608989fd93ba3281192ed87b9676da))
* **deps:** bump types-requests from 2.28.11.17 to 2.29.0.0 ([#219](https://github.com/juissi-t/in-game-messages/issues/219)) ([0f66109](https://github.com/juissi-t/in-game-messages/commit/0f661091762b0943c223894c49d807a9eb0e1788))

## [0.3.6](https://github.com/juissi-t/in-game-messages/compare/v0.3.5...v0.3.6) (2023-04-17)


### Bug Fixes

* **deps:** bump mypy from 1.1.1 to 1.2.0 ([#211](https://github.com/juissi-t/in-game-messages/issues/211)) ([0af6e1a](https://github.com/juissi-t/in-game-messages/commit/0af6e1a5364da53f68a4ad016a34522f87afb7e5))
* **deps:** bump pytest from 7.2.2 to 7.3.0 ([#209](https://github.com/juissi-t/in-game-messages/issues/209)) ([ca4cd7e](https://github.com/juissi-t/in-game-messages/commit/ca4cd7e1a772b33b2be58eca0123e9b397871fa0))
* **deps:** bump pytest from 7.2.2 to 7.3.0 ([#209](https://github.com/juissi-t/in-game-messages/issues/209)) ([da1e6c1](https://github.com/juissi-t/in-game-messages/commit/da1e6c16beb41d3cd1291230044130fd1e222bea))
* **deps:** bump pytest from 7.3.0 to 7.3.1 ([#213](https://github.com/juissi-t/in-game-messages/issues/213)) ([b191de8](https://github.com/juissi-t/in-game-messages/commit/b191de8295cab16c81c89abeb7c0ee62ded40205))
* **deps:** bump python ([#212](https://github.com/juissi-t/in-game-messages/issues/212)) ([3c4c176](https://github.com/juissi-t/in-game-messages/commit/3c4c17694c3d51d3532daf6ab44d66c33f77bd61))
* **deps:** bump setuptools from 67.6.0 to 67.6.1 ([#206](https://github.com/juissi-t/in-game-messages/issues/206)) ([a09c1ae](https://github.com/juissi-t/in-game-messages/commit/a09c1aecbd9a9904f246231a269bde850dccc9ac))
* **deps:** bump slack-sdk from 3.20.2 to 3.21.0 ([#210](https://github.com/juissi-t/in-game-messages/issues/210)) ([d3a005b](https://github.com/juissi-t/in-game-messages/commit/d3a005bd0d9ea75ec599476ebc1a12a0ec691728))
* **deps:** bump slack-sdk from 3.21.0 to 3.21.1 ([#214](https://github.com/juissi-t/in-game-messages/issues/214)) ([24d269c](https://github.com/juissi-t/in-game-messages/commit/24d269cd0df49f075e741dfacc5fb8cac6a89a23))
* Use fix(deps) prefix ind dependabot config to trigger releases ([#208](https://github.com/juissi-t/in-game-messages/issues/208)) ([98ed878](https://github.com/juissi-t/in-game-messages/commit/98ed87856e77a0eaf6571704d24ebbc3af7cbaca))

## [0.3.5](https://github.com/juissi-t/in-game-messages/compare/v0.3.4...v0.3.5) (2023-03-29)


### Bug Fixes

* Truncate embed descriptions to &lt;4096 characters ([#201](https://github.com/juissi-t/in-game-messages/issues/201)) ([8734e60](https://github.com/juissi-t/in-game-messages/commit/8734e602932288859637f2d2151fc72cfc04b6fd))

## [0.3.4](https://github.com/juissi-t/in-game-messages/compare/v0.3.3...v0.3.4) (2023-03-13)


### Bug Fixes

* Add some more paths to .gitignore ([#195](https://github.com/juissi-t/in-game-messages/issues/195)) ([f92796c](https://github.com/juissi-t/in-game-messages/commit/f92796c5ad18fa899ea1ad21cb7a4d6d35dc8acc))
* Fix some linter errors ([#193](https://github.com/juissi-t/in-game-messages/issues/193)) ([9858ea0](https://github.com/juissi-t/in-game-messages/commit/9858ea03f96bf98aa1f96d73542e102416cee11d))

## [0.3.3](https://github.com/juissi-t/in-game-messages/compare/v0.3.2...v0.3.3) (2023-02-20)


### Bug Fixes

* Pin release-please version in GHA pipeline ([#180](https://github.com/juissi-t/in-game-messages/issues/180)) ([2e22bda](https://github.com/juissi-t/in-game-messages/commit/2e22bdafad715d3fbf06bc230fedaf07a45913f7))
* Use PAT in release pipeline ([#182](https://github.com/juissi-t/in-game-messages/issues/182)) ([389f7fd](https://github.com/juissi-t/in-game-messages/commit/389f7fd9bcb9566ca857931fd491f3697e0553a2))

## [0.3.2](https://github.com/juissi-t/in-game-messages/compare/v0.3.1...v0.3.2) (2023-02-16)


### Bug Fixes

* Use version as container tag ([#170](https://github.com/juissi-t/in-game-messages/issues/170)) ([ab7f795](https://github.com/juissi-t/in-game-messages/commit/ab7f795ce115d77f2fdddbd400a9e72f86d9ee8a))

## [0.3.1](https://github.com/juissi-t/in-game-messages/compare/v0.3.0...v0.3.1) (2023-02-16)


### Bug Fixes

* **cd:** Use correct name for release step ([#168](https://github.com/juissi-t/in-game-messages/issues/168)) ([8e9678b](https://github.com/juissi-t/in-game-messages/commit/8e9678b07d5ec710fb42849b3e4935e88a721796))

## [0.3.0](https://github.com/juissi-t/in-game-messages/compare/v0.2.0...v0.3.0) (2023-02-16)


### Features

* Move container build to run after release ([#166](https://github.com/juissi-t/in-game-messages/issues/166)) ([17ef13e](https://github.com/juissi-t/in-game-messages/commit/17ef13ead3bc63176c0de444869b31cf0df42a5e))

## [0.2.0](https://github.com/juissi-t/in-game-messages/compare/0.1.0...v0.2.0) (2023-02-16)


### Features

* Do release on merge to main, build and push container on new release ([#160](https://github.com/juissi-t/in-game-messages/issues/160)) ([b2a2af4](https://github.com/juissi-t/in-game-messages/commit/b2a2af4667c151ee2536327fb72a1d43e71766b6))


### Bug Fixes

* Add more permissions to release workflow ([#162](https://github.com/juissi-t/in-game-messages/issues/162)) ([5f42af6](https://github.com/juissi-t/in-game-messages/commit/5f42af662eb3bcff71f0daede4794b6c7fa8be34))
* try to fix releasing again ([#163](https://github.com/juissi-t/in-game-messages/issues/163)) ([9fcce11](https://github.com/juissi-t/in-game-messages/commit/9fcce110849757b12ad11398dfbc48aacaba7002))
* try to fix releasing again ([#164](https://github.com/juissi-t/in-game-messages/issues/164)) ([78a86ca](https://github.com/juissi-t/in-game-messages/commit/78a86ca15eb7a7adce384d73f9d4790f29adc6e9))
* Use correct package name ([#161](https://github.com/juissi-t/in-game-messages/issues/161)) ([963ec74](https://github.com/juissi-t/in-game-messages/commit/963ec7494ddd09d3f4f294161ed9fc853df2cb57))
