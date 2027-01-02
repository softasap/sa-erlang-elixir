sa-erlang-elixir
================

[![Build Status](https://travis-ci.org/softasap/sa-erlang-elixir.svg?branch=master)](https://travis-ci.org/softasap/sa-erlang-elixir)

Installs erlang language (https://www.erlang.org/) and, optionally, elixir (http://elixir-lang.org/).


Erlang is a general-purpose, concurrent, functional programming language. It is also a garbage-collected runtime system. The sequential subset of Erlang supports eager evaluation, single assignment, and dynamic typing.

Elixir is a dynamic, functional language designed for building scalable and maintainable applications.

Elixir leverages the Erlang VM, known for running low-latency, distributed and fault-tolerant systems, while also being successfully used in web development and the embedded software domain.

Example of usage (all parameters are optional)

Simple

```YAML
  roles:
    - {
        role: "sa-erlang-elixir"
      }
```

Advanced:


```YAML
  roles:
    - {
        role: "sa-erlang-elixir",
        option_install_elixir: false,
        erlang_package: erlang,
        erlang_additional_packages: []  
      }
```

Version policy (since the boilerplate migration)
-----------------------------------------------

Both Erlang and Elixir are now installed **from the distro repositories**
(`erlang` / `elixir` packages — apt on Debian/Ubuntu, apk on Alpine). The
legacy source was the **Erlang Solutions** apt repository at
`packages.erlang-solutions.com`, plus the older `dl.bintray.com` era —
**bintray shut down in 2021 and that repository is dead**, so the role no
longer points at it.

Because the installs are distro-tracked, the exact versions are frozen per
distribution by design, and the distro `elixir` package always pulls the
matching erlang ABI (so the two stay compatible). Observed spread
(2026-12): OTP **25** / Elixir **1.14** on Ubuntu 24.04 and Alpine 3.18,
OTP **27** / Elixir **1.18** on Debian 13 and Ubuntu 26.04. Current
upstream is Erlang/OTP **29** and Elixir **1.20.5**.

To install a newer Erlang/Elixir than your distro ships, use the upstream
Elixir release tooling (the official `install.sh` installs a matched
precompiled OTP + Elixir pair, e.g. `elixir@1.20.5 otp@29`) — this role
deliberately stays on distro packages so the two languages never drift out
of ABI step.

Supported platforms
-------------------

* Debian / Ubuntu (apt): `erlang` + `elixir`
* Alpine (apk, community repo): `erlang` + `elixir`

Rocky Linux / EL 9 is **not** supported for this role: Erlang is available
in EPEL 9, but Elixir is not packaged anywhere in EL 9 (AppStream, BaseOS
or EPEL), and Elixir is half of this role's product.

See https://www.erlang-solutions.com/resources/download.html for details

> NOTE: the Erlang Solutions package repository referenced below is
> **discontinued** (and the older `dl.bintray.com` host is gone). The FAQ
> text is retained for historical context about the `erlang` vs `esl-erlang`
> package split; the role itself installs from distro repos now.

1. What is the erlang package?
Erlang/OTP Platform is a complex system composed of many smaller applications (modules). Installing the erlang package automatically installs the entire OTP suite. Since some of the more advanced users might want to download only a specific selection of modules, Erlang/OTP has been divided into smaller packages (all with the prefix erlang-) that can be installed without launching the erlang package.
2. What is esl-erlang, how is it different from erlang? Have you removed it from repositories?
The esl-erlang package is a file containg the complete installation: it includes the Erlang/OTP platform and all of its applications. The erlang package is a frontend to a number of smaller packages. Currently we support both erlang and esl-erlang.
Note that the split packages have multiple advantages:
seamless replacement of the available packages,
other packages have dependencies on erlang, not esl-erlang,
if your disk-space is low, you can get rid of some unused parts; erlang-base needs only ~13MB of space.


Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-erlang-elixir` role using the command


`
   ansible-galaxy install softasap.sa-erlang-elixir
`

the role will be available in the folder `library/softasap.sa-erlang-elixir`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-erlang-elixir"
       }

```

requirements.yml snippet:

```YAML
- src: softasap.sa-erlang-elixir
  name: sa-erlang-elixir
```

Testing
-------

The role ships molecule scenarios (libvirt + docker) that install Erlang and
Elixir and then **execute both runtimes** as an acceptance check: `erl`
reports its OTP release and computes `sum(1..100)`, and `elixir` recomputes
a `sha256` of a control-side payload that is compared against an
independently computed hash.



Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:   

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
