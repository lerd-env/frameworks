<h1 align="center">Lerd Framework Store</h1>

<p align="center">
  The community-driven store of framework definitions that powers <a href="https://lerd.sh">Lerd</a>.<br>
  Teach Lerd a new framework by editing YAML, in PHP or any other language, no binary release required.
</p>

<p align="center">
  <a href="https://lerd.sh"><img src="https://img.shields.io/badge/part%20of-lerd-ff2d20" alt="Part of Lerd"></a>
  <a href="https://lerd.sh/usage/frameworks"><img src="https://img.shields.io/badge/docs-lerd.sh-blue" alt="Docs"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <img src=".github/logos/bedrock.svg" width="44" height="44" alt="Bedrock" title="Bedrock">
  <img src=".github/logos/cakephp.svg" width="44" height="44" alt="CakePHP" title="CakePHP">
  <img src=".github/logos/codeigniter.svg" width="44" height="44" alt="CodeIgniter" title="CodeIgniter">
  <img src=".github/logos/contao.svg" width="44" height="44" alt="Contao" title="Contao">
  <img src=".github/logos/craft.svg" width="44" height="44" alt="Craft CMS" title="Craft CMS">
  <img src=".github/logos/drupal.svg" width="44" height="44" alt="Drupal" title="Drupal">
  <img src=".github/logos/expressionengine.svg" width="44" height="44" alt="ExpressionEngine" title="ExpressionEngine">
  <img src=".github/logos/hydephp.svg" width="44" height="44" alt="HydePHP" title="HydePHP">
  <img src=".github/logos/jigsaw.svg" width="44" height="44" alt="Jigsaw" title="Jigsaw">
  <img src=".github/logos/joomla.svg" width="44" height="44" alt="Joomla!" title="Joomla!">
  <img src=".github/logos/kirby.svg" width="44" height="44" alt="Kirby" title="Kirby">
  <img src=".github/logos/laminas.svg" width="44" height="44" alt="Laminas" title="Laminas">
  <img src=".github/logos/laravel.svg" width="44" height="44" alt="Laravel" title="Laravel">
  <img src=".github/logos/lumen.svg" width="44" height="44" alt="Lumen" title="Lumen">
  <img src=".github/logos/magento.svg" width="44" height="44" alt="Magento" title="Magento">
  <img src=".github/logos/october.svg" width="44" height="44" alt="October CMS" title="October CMS">
  <img src=".github/logos/sculpin.svg" width="44" height="44" alt="Sculpin" title="Sculpin">
  <img src=".github/logos/slim.svg" width="44" height="44" alt="Slim" title="Slim">
  <img src=".github/logos/statamic.svg" width="44" height="44" alt="Statamic" title="Statamic">
  <img src=".github/logos/sulu.svg" width="44" height="44" alt="Sulu" title="Sulu">
  <img src=".github/logos/symfony.svg" width="44" height="44" alt="Symfony" title="Symfony">
  <img src=".github/logos/tempest.svg" width="44" height="44" alt="Tempest" title="Tempest">
  <img src=".github/logos/testbench.svg" width="44" height="44" alt="Testbench" title="Testbench">
  <img src=".github/logos/typo3.svg" width="44" height="44" alt="TYPO3" title="TYPO3">
  <img src=".github/logos/winter.svg" width="44" height="44" alt="Winter CMS" title="Winter CMS">
  <img src=".github/logos/wordpress.svg" width="44" height="44" alt="WordPress" title="WordPress">
  <img src=".github/logos/yii.svg" width="44" height="44" alt="Yii" title="Yii">
</p>

<p align="center">
  <strong>PHP first, and not only PHP</strong><br>
  <img src=".github/logos/docusaurus.svg" width="44" height="44" alt="Docusaurus" title="Docusaurus">
  <img src=".github/logos/nestjs.svg" width="44" height="44" alt="NestJS" title="NestJS">
  <img src=".github/logos/nextjs.svg" width="44" height="44" alt="Next.js" title="Next.js">
  <img src=".github/logos/django.svg" width="44" height="44" alt="Django" title="Django">
  <img src=".github/logos/rails.svg" width="44" height="44" alt="Rails" title="Rails">
  <img src=".github/logos/axum.svg" width="44" height="44" alt="Axum" title="Axum">
  <img src=".github/logos/laravel-rust.svg" width="44" height="44" alt="Laravel for Rust" title="Laravel for Rust">
  <img src=".github/logos/laravel-go.svg" width="44" height="44" alt="Laravel Go" title="Laravel Go">
  <img src=".github/logos/goravel.svg" width="44" height="44" alt="Goravel" title="Goravel">
</p>

When you run `lerd link` on a project, Lerd detects which framework it is and pulls the matching definition from this store — then it knows how to serve it, which workers to run, how to set up its `.env`, how to scaffold it, and how to health-check it. Everything is a versioned YAML file. Add a framework here and every Lerd install can use it within 24 hours, with no new Lerd release and no Go code.

That's the whole point: **Lerd is framework-agnostic, and this repo is where that agnosticism lives.** Laravel, Symfony, WordPress, Drupal, CakePHP, CodeIgniter, Statamic, Sulu, Winter CMS, October CMS, Magento, Tempest, Yii, Slim, Laminas, Contao, Craft CMS, Joomla!, ExpressionEngine, Kirby, HydePHP, Jigsaw, Sculpin, Docusaurus, NestJS, Next.js, Django, Rails, Axum, Laravel for Rust, Laravel Go and Goravel are all defined here — not hardcoded in the binary — and so is whatever framework you add next.

## Not only PHP

A NestJS API, a Django site or a Rails app gets the same treatment as a Laravel one: its own HTTPS domain, database and Redis wired into its env file, workers, commands and health checks. Lerd runs the project's dev server and puts nginx in front of it, so every site in a stack sits side by side whatever it is written in. If another Node, Python, Ruby or Rust framework is missing, [it takes one YAML file](#frameworks-that-are-not-php).

These need a Lerd release that knows them, newer than 1.39. An older one ignores them and keeps treating such a project as it did before.

## What a definition powers

A single `frameworks/<name>/<version>.yaml` teaches Lerd to:

- 🔎 **Auto-detect** the framework and its major version on `lerd link`, from lockfiles, marker files, or an entry in `composer.json`, `package.json`, `requirements.txt`, `pyproject.toml`, `Gemfile`, `Cargo.toml` or `go.mod`
- 🐘 **Pin PHP** to the versions the framework supports, so the right runtime is selected automatically
- 🌱 **Set up `.env`** — wire database, cache, and service hosts, generate app keys, and apply framework-specific defaults
- ⚒️ **Run the right workers** — queue, schedule, Horizon, Reverb, a host-side Vite dev server, and more, each self-healing and idle-suspendable
- 🚀 **Scaffold new projects** with the framework's own `create-project` command
- 🩺 **Health-check** the site through Lerd's framework-agnostic doctor, with checks declared right in the definition
- 🧪 **Drive the Tinker REPL**, custom commands, log tails, and post-link setup steps (migrations, `storage:link`, and friends)

All of it is data. None of it ships in the binary.

## Available frameworks

### PHP

| | Framework | Versions | Detected by |
|:-:|---|---|---|
| <img src=".github/logos/bedrock.svg" width="28" height="28" alt=""> | **Bedrock** | `1` | `web/wp-config.php` file or `web/wp/wp-login.php` file |
| <img src=".github/logos/cakephp.svg" width="28" height="28" alt=""> | **CakePHP** | `5` `4` `3` | `bin/cake` file or `cakephp/cakephp` in composer.json |
| <img src=".github/logos/codeigniter.svg" width="28" height="28" alt=""> | **CodeIgniter** | `4` `3` | `spark` file or `codeigniter4/framework` in composer.json |
| <img src=".github/logos/contao.svg" width="28" height="28" alt=""> | **Contao** | `6` `5` | `contao/manager-bundle` or `contao/core-bundle` in composer.json |
| <img src=".github/logos/craft.svg" width="28" height="28" alt=""> | **Craft CMS** | `5` `4` | `craftcms/cms` in composer.json |
| <img src=".github/logos/drupal.svg" width="28" height="28" alt=""> | **Drupal** | `11` `10` `9` `8` | `drupal/core-recommended` or `drupal/core` in composer.json |
| <img src=".github/logos/expressionengine.svg" width="28" height="28" alt=""> | **ExpressionEngine** | `7` | `system/ee/ExpressionEngine/Boot/boot.php` file |
| <img src=".github/logos/hydephp.svg" width="28" height="28" alt=""> | **HydePHP** | `2` | `hyde/framework` in composer.json |
| <img src=".github/logos/jigsaw.svg" width="28" height="28" alt=""> | **Jigsaw** | `1` | `tightenco/jigsaw` in composer.json |
| <img src=".github/logos/joomla.svg" width="28" height="28" alt=""> | **Joomla!** | `6` `5` | `administrator/manifests/files/joomla.xml` file |
| <img src=".github/logos/kirby.svg" width="28" height="28" alt=""> | **Kirby** | `5` `4` | `getkirby/cms` in composer.json or `kirby/bootstrap.php` file |
| <img src=".github/logos/laminas.svg" width="28" height="28" alt=""> | **Laminas** | `3` | `laminas/laminas-mvc` or `zendframework/zend-mvc` in composer.json |
| <img src=".github/logos/laravel.svg" width="28" height="28" alt=""> | **Laravel** | `13` `12` `11` `10` `9` `8` `7` `6` | `artisan` file or `laravel/framework` in composer.json |
| <img src=".github/logos/lumen.svg" width="28" height="28" alt=""> | **Lumen** | `11` `10` `9` `8` `7` `6` | `laravel/lumen-framework` in composer.json |
| <img src=".github/logos/magento.svg" width="28" height="28" alt=""> | **Magento** | `2` | `bin/magento` file or `magento/product-community-edition` in composer.json |
| <img src=".github/logos/october.svg" width="28" height="28" alt=""> | **October CMS** | `4` `3` | `october/rain` in composer.json |
| <img src=".github/logos/sculpin.svg" width="28" height="28" alt=""> | **Sculpin** | `3` | `sculpin/sculpin` in composer.json |
| <img src=".github/logos/slim.svg" width="28" height="28" alt=""> | **Slim** | `4` | `slim/slim` in composer.json |
| <img src=".github/logos/statamic.svg" width="28" height="28" alt=""> | **Statamic** | `6` `5` `4` `3` | `statamic/cms` in composer.json |
| <img src=".github/logos/sulu.svg" width="28" height="28" alt=""> | **Sulu** | `3` | `sulu/sulu` in composer.json |
| <img src=".github/logos/symfony.svg" width="28" height="28" alt=""> | **Symfony** | `8` `7` `6` `5` `4` | `symfony.lock` file or `symfony/framework-bundle` in composer.json |
| <img src=".github/logos/tempest.svg" width="28" height="28" alt=""> | **Tempest** | `3` | `tempest` file or `tempest/framework` in composer.json |
| <img src=".github/logos/testbench.svg" width="28" height="28" alt=""> | **Testbench** | `11` | `testbench.yaml` file (a Laravel package served from its Orchestra Testbench workbench) |
| <img src=".github/logos/typo3.svg" width="28" height="28" alt=""> | **TYPO3** | `14` `13` `12` `11` `10` | `typo3/cms-core` in composer.json or `public/typo3` directory |
| <img src=".github/logos/winter.svg" width="28" height="28" alt=""> | **Winter CMS** | `1` | `winter/wn-system-module` in composer.json |
| <img src=".github/logos/wordpress.svg" width="28" height="28" alt=""> | **WordPress** | `7` `6` `5` | `wp-login.php` file or `wp-config.php` file |
| <img src=".github/logos/yii.svg" width="28" height="28" alt=""> | **Yii** | `3` `2` | `yii` file or `yiisoft/yii2` in composer.json |

### Node, Python, Ruby and Rust

| | Framework | Language | Versions | Detected by |
|:-:|---|---|---|---|
| <img src=".github/logos/docusaurus.svg" width="28" height="28" alt=""> | **Docusaurus** | Node | `3` | `@docusaurus/core` in package.json |
| <img src=".github/logos/nestjs.svg" width="28" height="28" alt=""> | **NestJS** | Node | `12` | `@nestjs/core` in package.json |
| <img src=".github/logos/nextjs.svg" width="28" height="28" alt=""> | **Next.js** | Node | `16` `15` `14` | `next` in package.json |
| <img src=".github/logos/django.svg" width="28" height="28" alt=""> | **Django** | Python | `6` | `django` in requirements.txt or pyproject.toml |
| <img src=".github/logos/rails.svg" width="28" height="28" alt=""> | **Rails** | Ruby | `8` | `rails` in Gemfile |
| <img src=".github/logos/axum.svg" width="28" height="28" alt=""> | **Axum** | Rust | `0` | `axum` in Cargo.toml |
| <img src=".github/logos/laravel-rust.svg" width="28" height="28" alt=""> | **Laravel for Rust** | Rust | `0` | `laravel-rust` in Cargo.toml |
| <img src=".github/logos/laravel-go.svg" width="28" height="28" alt=""> | **Laravel Go** | Go | `0` | `go.laravel.com` in go.mod |
| <img src=".github/logos/goravel.svg" width="28" height="28" alt=""> | **Goravel** | Go | `1` | `github.com/goravel/framework` in go.mod |

**Docusaurus** — Run `lerd new docs --framework=docusaurus -- classic` to create a TypeScript site with the classic template. Omit `-- classic` to choose a template interactively. Lerd starts the local Docusaurus CLI without opening a browser and assigns a port to each site and worktree.

**Next.js** — Add the site's hostname to [`allowedDevOrigins`](https://nextjs.org/docs/app/api-reference/config/next-config-js/allowedDevOrigins) in `next.config.*` and restart the dev server. For `https://shop.test`, use `allowedDevOrigins: ['shop.test', '*.shop.test']`, where the second entry covers its worktrees. Without it, Next.js 16 serves the page but blocks the dev server connection, so the page does not respond to clicks and Fast Refresh does not work. Open **Doctor** in the dashboard or run `lerd site:doctor` to check for the setting. Leave the port out of the `dev` script so Next.js can use the `PORT` Lerd assigns.

Don't see yours? [Add it](#contributing) — that's what this repo is for.

## Available packages

Some of what a project needs is not the framework's at all: a Horizon worker
belongs to `laravel/horizon`, not to Laravel 12. Those declarations live in
`packages/`, one file per composer package, and Lerd merges them into whatever
definition your project resolved when its `composer.json` requires the package.

| Package | What it adds | Applies to |
|---------|--------------|------------|
| `apache-solr-for-typo3/solr` | suggests the `solr` service, ticked | TYPO3 |
| `cakephp/migrations` | `migrate` command | CakePHP 3+ |
| `cakephp/queue` | `queue` worker | CakePHP 5+ |
| `codeigniter4/queue` | `queue` worker, `queue:retry`, `queue:failed`, `queue:flush` commands | CodeIgniter 4+ |
| `doctrine/doctrine-fixtures-bundle` | `doctrine:fixtures:load` command, 1 setup step | Symfony 4+, Sulu 3+ |
| `doctrine/doctrine-migrations-bundle` | `doctrine:migrations:migrate` command, 1 setup step | Symfony 4+, Sulu 3+ |
| `doctrine/mongodb-odm-bundle` | suggests the `mongo` service, ticked | Symfony |
| `drupal/elasticsearch_connector` | suggests `elasticsearch`, or `opensearch` when that is what runs | Drupal |
| `drupal/memcache` | suggests the `memcached` service, ticked | Drupal |
| `drupal/redis` | suggests `redis`, or `valkey` when that is what runs | Drupal |
| `drupal/search_api_opensearch` | suggests the `opensearch` service, ticked | Drupal |
| `drupal/search_api_solr` | suggests the `solr` service, ticked | Drupal 9+ |
| `drush/drush` | `cron` worker, `site:install`, `cr`, `uli`, `updb`, `cex`, `cim` commands, 3 setup steps | Drupal 8+ |
| `elasticsearch/elasticsearch` | suggests the `elasticsearch` service, ticked | any framework |
| `filament/filament` | `filament:install`, `make:filament-user`, `filament:upgrade`, `filament:optimize`, `filament:optimize-clear` and five `make:filament-*` generator commands, 2 setup steps, 2 doctor checks | Laravel 10+ |
| `friendsofsymfony/elastica-bundle` | suggests the `elasticsearch` service, ticked | Symfony |
| `gotenberg/gotenberg-php` | suggests the `gotenberg` service, ticked | any framework |
| `helhum/typo3-console` | `setup` command | TYPO3 10-11 |
| `inertiajs/inertia-laravel` | `ssr` worker | Laravel 9+ |
| `inspector-apm/inspector-php` | reported faults shown in the Debug window | any framework |
| `laravel/cashier` | suggests the `stripe-mock` service, ticked | Laravel |
| `laravel/cloud-cli` | `cloud` runs on the host PHP | any framework |
| `laravel/dusk` | suggests the `selenium` service, ticked | Laravel |
| `laravel/horizon` | `horizon` worker, suggests `redis`, or `valkey` when that is what runs | Laravel 6+ |
| `laravel/reverb` | `reverb` worker | Laravel 11+ |
| `league/flysystem-aws-s3-v3` | suggests `rustfs`, or `localstack` when that is what runs | any framework |
| `meilisearch/meilisearch-php` | suggests the `meilisearch` service, ticked | any framework |
| `meilisearch/search-bundle` | suggests the `meilisearch` service, ticked | Symfony |
| `mongodb/laravel-mongodb` | suggests the `mongo` service, ticked | Laravel |
| `mongodb/mongodb` | suggests the `mongo` service, ticked | any framework |
| `monolog/monolog` | log records captured into the Debug window | any framework |
| `nativephp/desktop` | `native` worker, `native:install`, `native:publish`, `native:build` commands, 1 doctor check | Laravel 11+ |
| `nativephp/electron` | `native` worker, `native:install`, `native:build` commands, 1 doctor check | Laravel 11+ |
| `nativephp/mobile` | `native:install-mobile`, `native:jump`, `native:run`, `native:open` commands, 3 doctor checks | Laravel 11+ |
| `opensearch-project/opensearch-php` | suggests the `opensearch` service, ticked | any framework |
| `pda/pheanstalk` | suggests the `beanstalkd` service, ticked | any framework |
| `php-amqplib/php-amqplib` | suggests the `rabbitmq` service, ticked | any framework |
| `predis/predis` | suggests `redis`, or `valkey` when that is what runs | any framework |
| `pusher/pusher-php-server` | suggests the `soketi` service, ticked | any framework |
| `sensiolabs/gotenberg-bundle` | suggests the `gotenberg` service, ticked | Symfony |
| `sentry/sentry` | captured exceptions and messages shown in the Debug window | any framework |
| `smi2/phpclickhouse` | suggests the `clickhouse` service, ticked | any framework |
| `spatie/ray` | `ray()` calls captured into the Debug window | any framework |
| `stripe/stripe-php` | suggests the `stripe-mock` service, ticked | any framework |
| `symfony/amqp-messenger` | suggests the `rabbitmq` service, ticked | Symfony |
| `symfony/beanstalkd-messenger` | suggests the `beanstalkd` service, ticked | Symfony |
| `symfony/mercure-bundle` | suggests the `mercure` service, ticked | Symfony |
| `symfony/messenger` | `messenger` worker | Symfony 4+ |
| `symfony/notifier` | SMS, chat and push shown in the Debug window | any framework |
| `symfony/panther` | suggests the `selenium` service, ticked | Symfony |
| `symfony/redis-messenger` | suggests `redis`, or `valkey` when that is what runs | Symfony |
| `symfony/scheduler` | `scheduler` worker | Symfony 8+ |
| `tempest/command-bus` | `command_bus` worker | Tempest 3+ |
| `tempest/database` | 1 setup step | Tempest 3+ |
| `typesense/typesense-php` | suggests the `typesense` service, ticked | any framework |
| `typo3/cms-scheduler` | `scheduler` worker, `scheduler` command | TYPO3 10+ |
| `vladimir-yuldashev/laravel-queue-rabbitmq` | suggests the `rabbitmq` service, ticked | Laravel |

Missing one you use? [Add it](#package-definitions) — a package file is a dozen
lines, and it reaches every install within 24 hours like anything else here.

## Usage

You rarely touch the store directly: link a project and Lerd offers to install the matching definition for you. When you want to manage it by hand:

```bash
lerd framework search                # list everything available
lerd framework search symfony        # search by name
lerd framework install symfony       # auto-detects the version from composer.lock
lerd framework install laravel@12    # install a specific major version
lerd framework list --check          # compare your local definitions against the store
lerd framework update                # refresh all installed definitions
```

Installed definitions auto-refresh every 24 hours, so improvements landed here reach existing installs without an update.

## Contributing

New frameworks and version bumps are welcome — this store is only as good as the community around it.

1. Fork this repo
2. Add or update `frameworks/<name>/<version>.yaml`, or `packages/<vendor>-<name>.yaml` for something a composer package owns (see below)
3. Add the framework's own mark as `frameworks/<name>.svg` (see below), then run `python3 .github/scripts/readme_logos.py` to draw it for this README
4. Add or update the entry in `frameworks/index.json` (name, label, versions, latest, detect rules), list a new package under `packages`, and a new [starter](#starters) under `starters`
5. Open a pull request

### Definition schema

Every definition declares a `version` matching the major release it targets, plus detection rules and whichever capabilities apply:

```yaml
name: myframework
version: "7"
label: My Framework
color: "#4a90d9"
public_dir: public
create: composer create-project myvendor/myapp:^7.0
detect:
  - composer: myvendor/myframework
php:
  min: "8.2"
env:
  # database/cache/service wiring, app key generation
workers:
  # queue, schedule, and other long-running processes
setup:
  # post-link commands (migrations, symlinks)
doctor:
  # declarative health checks
```

The `create` command is what `lerd new` hands to composer, and it has to name the
major the file is for. `lerd new` asks which major to scaffold and resolves this
definition from the answer, so a command that leaves the package unconstrained
installs the newest release whatever was picked, and the project on disk ends up
a major the definition was never written for.

### Frameworks that are not PHP

A framework served by its own dev server declares that server in place of a PHP range:

```yaml
name: myframework
version: "3"
label: My Framework
color: "#4a90d9"
public_dir: .
composer: "false"
detect:
  - package: {file: package.json, name: "@myvendor/core"}
    version_file: package.json
    version_pattern: '"@myvendor/core"\s*:\s*"[^0-9"]*(\d+)'
dev_server:
  command: npm run dev
  port: 3000
  move_port: true        # it binds the PORT lerd injects, so it may start on another
  create: npx --yes @myvendor/cli@3 new
env:
  # database/cache/service wiring, as for a PHP framework
workers:
  queue:
    label: Queue
    command: npm run queue
    host: true           # there is no container to run it in
```

A server that has to compile first, as Axum, Laravel for Rust and Laravel Go do, also declares `build` (what to run and which paths to watch), and may declare `socket` and suggested `tools`; see [Servers that compile first](https://lerd.sh/usage/framework-definitions#servers-that-compile-first).

`package:` reads `package.json`, `requirements.txt`, `pyproject.toml`, `Gemfile`, `Cargo.toml` or `go.mod`. Detect with it and never with `file:`, and keep the scaffold command under `dev_server` rather than at the top level: a Lerd that predates these keys ignores both, while a `file:` rule or a top-level `create` would make it serve the project as PHP. The [framework definitions guide](https://lerd.sh/usage/framework-definitions) covers the rest.

### Package definitions

Most workers and commands are not really the framework's. A Horizon worker belongs
to `laravel/horizon`, a fixtures command to `doctrine/doctrine-fixtures-bundle`,
and written into the version files each one has to be repeated in every major of
every framework that can carry the package, then corrected in all of them at once.

A package declares them once, as `packages/<vendor>-<name>.yaml`, a sibling of the
`frameworks/` directory since a package is not a version of a framework, with the
composer name written as one file name:

```yaml
package: laravel/horizon
frameworks:                 # optional: which frameworks, and which of their majors
  - name: laravel
    min: "6"                # inclusive, as is max:, and either may be omitted
workers:                    # same shape as a definition's own
commands:
setup:
doctor:
```

Workers, commands, setup steps, doctor checks, capture seams and the `test`
runner are the whole schema; env wiring, detection and services stay with the framework. Lerd merges
the package onto the resolved definition when the project requires it in its
`composer.json` and the framework falls inside the range, an empty `frameworks:`
list meaning every framework. The package wins a name collision with the version
file, which is what lets an entry move here without being shadowed by the copy
it left behind. List the package under `packages` in `frameworks/index.json` as
`{"name": "vendor/package"}`, which is where lerd reads the set from; a file
nothing lists is never fetched. Only composer names belong there: every lerd
since the package layer fetches each entry of `packages` on `lerd update` and
refuses a name composer could not publish, so anything else, an npm package
say, gets an index key of its own that those versions never read. The schema
guard refuses a non-composer name under `packages`.

A capture seam names a method the Debug window should report, for a library
whose own call is the event rather than the start of one. It belongs to the
package rather than to any framework whenever the class it names ships with the
package, which is the usual case:

```yaml
devtools:
  captures:
    - kind: ray              # what lerd makes of the call
      class: Spatie\Ray\Ray  # or implements: / extends:
      method: sendRequest
```

Pick a method whose arguments are declared parameters, since a variadic one
carries them where the capture cannot read them. A kind lerd does not know is
ignored, so a seam can be published before the release that reads it.

When a major of the package itself changes what lerd runs, give that major its
own file, `<vendor>-<name>@<major>.yaml`, and list the majors in the index entry
(`{"name": "drush/drush", "versions": ["13", "11"], "latest": "13"}`). A
versioned file serves its own major and every later one until the next versioned
file, and the unversioned file serves everything below the first of them, so
adding a major is adding one file and no project is moved onto a definition
written for a version it does not have. Keep the unversioned file: it is what
older projects are served.

Each file is the whole answer for the versions it serves, not a patch on the one
before it. What a major *removes* has to be said out loud, since the copy the
declaration was lifted out of is still in the framework's version files and
silence there means keep it:

```yaml
removes:
  commands: [horizon:snapshot]
  workers: [horizon-metrics]
  setup: ["Publish Horizon assets"]   # a setup step by its label
  doctor: [horizon_supervisor]
```

#### Browser events

A frontend library reports what goes wrong through DOM events of its own, which
lerd's browser capture records once it knows their names. The package that ships
the library declares them in a `browser:` block, and lerd offers them as a preset
for any project that requires the package:

```yaml
package: "@inertiajs/vue3"
type: npm                  # optional: composer (the default) or npm
browser:
  preset: inertia          # packages sharing a preset are offered as one
  label: Inertia.js
  events:
    - event: inertia:invalid
      label: Inertia invalid response
      message: detail.response          # where in the event the message is
```

An npm package lives in `packages/npm-<scope>-<name>.yaml`, its scope's `@`
dropped (`npm-inertiajs-vue3.yaml`, `npm-vite.yaml`), and is listed in the index
under `npm_packages` rather than `packages`: a lerd that predates npm packages
fetches every entry of `packages` on `lerd update` and would count an npm name
as a failure, while it never reads a key it does not know. It also reads a
composer package's file without the keys it does not know, so a `browser:`
block reaches only the versions that use it.

The copies a package was lifted out of stay in the version files that already
shipped them: an install whose binary predates the package layer still reads
those, and deleting them would take the worker away from it. The package file is
the one that is maintained from here, since it is the one lerd prefers.

### Starters

A starter is another way to begin a project of a framework defined here, offered
by `lerd new` and the dashboard's site wizard once a framework and major are
picked. It lives in `starters/<framework>/<name>.yaml` and either swaps the
skeleton, requires packages into the framework's own, or both:

```yaml
starter: filament
label: Filament
description: A Laravel app with a Filament admin panel
framework:
  name: laravel
  min: "11"                # inclusive; max: works the same way, either may be omitted
require:                   # composer packages, an optional :constraint after each
  - filament/filament
```

`create:` in place of `require:` replaces the framework's create command, the
way the React, Vue and Livewire starter kits do. A starter runs nothing after
creation: the project is detected as its framework, so whatever a required
package needs to finish installing is a `setup:` step in that package's file,
where it also serves projects that required the package by hand.

List each starter in `frameworks/index.json` under `starters`, repeating its
`name`, `label`, `description` and `framework`; the schema guard fails a pull
request where the entry and the file disagree.

| Starter | Framework | Majors | Begins from |
|---|---|---|---|
| `filament` | Laravel | 11+ | `laravel/laravel` with `filament/filament` required |
| `react` | Laravel | 13+ | `laravel/react-starter-kit` |
| `vue` | Laravel | 13+ | `laravel/vue-starter-kit` |
| `livewire` | Laravel | 13+ | `laravel/livewire-starter-kit` |

### The framework's own mark

A framework used to be a text label everywhere lerd showed it. It can now carry
its logo: add `frameworks/<name>.svg` beside the versioned directory, and declare
a `color:` in the YAML for the tint lerd paints it in.

The mark is per family, not per version, so one file serves every release and it
sits next to `<name>/` rather than inside it. The colour lives in the YAML, which
only exists per version, so repeat the same `color:` in each version file.

It is **monochrome**: one silhouette of filled paths with no `fill`, `stroke`,
`style` or `class` of its own, in a bare `<svg viewBox="...">`. lerd strips
everything but the geometry on the way in, along with script, `foreignObject`,
event handlers and external references, then paints it in the declared colour.
Not a full colour logo, and not a wordmark, which is unreadable at the size this
renders. Take the mark, not the lockup.

The coloured tiles in this README are not the marks themselves. `.github/scripts/readme_logos.py` paints each one in its declared colour on a white tile, so GitHub shows it in either theme, and writes the result to `.github/logos/`, plus every tile in one `.github/logos.svg` that lerd's own README shows. Run it again whenever a framework, its mark or its colour changes, or CI flags the logos as stale.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="…"/></svg>
```

`color:` must be a plain hex literal, `#ff2d20` or `#abc`; anything else is
dropped and the framework renders as its label alone. A framework with a colour
but no mark still gets the tint. The marks currently in this repo come from
[Simple Icons](https://simpleicons.org), which is CC0, except Magento's, which
comes from the project's own repo.

See the [frameworks documentation](https://lerd.sh/usage/frameworks) for the full schema reference and every available field.

## License

MIT
