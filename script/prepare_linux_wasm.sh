#!/bin/bash
set -o errexit -o nounset -o pipefail

export DEBIAN_FRONTEND=noninteractive

apt-get update -y
apt-get install binutils build-essential -y
apt-get install software-properties-common -y
# region Tencent Code
# apt-get install python3 git curl wget -y
apt-get install python git curl wget -y
# endregion