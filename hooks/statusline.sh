#!/usr/bin/env bash
# Claude Code status line: model | cwd basename | ctx %
# Reads the status line JSON on stdin; uses only bash and jq; writes no files.
cat | jq -r '
  (.model.display_name // "Claude") as $m
  | ((.workspace.current_dir // .cwd // "") | sub("/+$"; "") | split("/") | last // "") as $d
  | (.context_window // {}) as $c
  | (if $c.used_percentage != null then $c.used_percentage
     elif ($c.current_usage != null and ($c.context_window_size // 0) > 0) then
       (($c.current_usage.input_tokens // 0)
        + ($c.current_usage.cache_creation_input_tokens // 0)
        + ($c.current_usage.cache_read_input_tokens // 0)) * 100 / $c.context_window_size
     else null end) as $p
  | "\($m) | \($d) | ctx \(if $p == null then "--" else "\($p | round)%" end)"
'
