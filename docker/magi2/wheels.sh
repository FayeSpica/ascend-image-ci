#!/usr/bin/env bash
set -euo pipefail
mkdir "$1/wheels"
cd "$1/wheels"
fetch_wheel() {
  curl -fsSL --retry 3 -o "${1##*/}" "https://files.pythonhosted.org/packages/$1"
  printf '%s  %s\n' "$2" "${1##*/}" | shasum -a 256 -c -
}
fetch_wheel 6f/e2/a944189f21aaa4e610b45596d5a4122df3f285bd61e22927367cc3ef8d12/mindiesd-3.4.0-cp312-cp312-manylinux_2_35_aarch64.whl 4ce485c67089c5b71324db56634d8da29daad512309da6cae016f26ed75bb580
fetch_wheel 9e/26/63eb393ad6b236425f16a78573b64a393f1f60b59a747bfc9edbf62260b8/ascend_catlass_dsl-2.2.0-cp312-cp312-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl 1bfdef5f93675c4a2a27ba1c259ca45fec6e51edba1c22cda48efe484b8f0847
