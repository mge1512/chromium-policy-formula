# chromium-policy-formula
#
# This file is part of chromium-policy-formula.
# Licensed under the Apache License, Version 2.0 (Apache-2.0); see LICENSE.
# SPDX-License-Identifier: Apache-2.0
#
# Writes a FLAT policy JSON file into each enabled browser's policy directory
# (Chrome / Chromium / Edge), under the configured level (managed or
# recommended). All three share the assembled common policy via map.jinja;
# Chrome and Edge additionally get their vendor-specific keys.

{% from "chromium-policy/map.jinja" import targets, cfg with context %}

{% for t in targets %}
{% if cfg.manage_dirs %}
chromium-policy-dir-{{ t.name }}:
  file.directory:
    - name: {{ salt['file.dirname'](t.file) }}
    - makedirs: True
    - mode: '0755'
    - user: root
    - group: root
{% endif %}

chromium-policy-json-{{ t.name }}:
  file.serialize:
    - name: {{ t.file }}
    - serializer: json
    - serializer_opts:
      - indent: 2
      - sort_keys: True
      - ensure_ascii: False
    - dataset: {{ t.policies | tojson }}
    - mode: '0644'
    - user: root
    - group: root
{%- if cfg.manage_dirs %}
    - require:
      - file: chromium-policy-dir-{{ t.name }}
{%- endif %}
{% endfor %}
