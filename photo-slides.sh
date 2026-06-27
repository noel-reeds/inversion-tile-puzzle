#!/usr/bin/env bash

for k in `seq 1, 1200` ;
do
    container="https://inversionrecruitment.blob.core.windows.net/find-the-code/(${k}).png"
    azcopy copy $container "nerd_alert"
done
