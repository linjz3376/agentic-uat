# 生成深度与条款台账闭合负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| TEMPLATE_FIRST_GRID | doc=book; req_ledger=0; ac_grid_first=yes; retrofitted_sources=yes | TEMPLATE_FIRST_VIOLATION |
| SHALLOW_FILE_RECON | doc=recon; listed_doc_filenames=12; listed_mappings=18; body_tables_opened=no | SHALLOW_FILE_RECON |
| SELF_REFERENTIAL_DENOM | doc=coverage; req_total=24; ac_total=24; req_is_ac_paraphrase=yes; pure_uncovered=0 | SELF_REFERENTIAL_DENOM |
| COARSE_PACKED_REQ | doc=coverage; fields_in_spec=15; req_rows_for_fields=1; req_text=表单字段正确 | COARSE_PACKED_REQ |
| ENTRY_CARD_OMITTED_DITTO | doc=entry_card; ac_total=24; card_rows=4; has_ditto_phrase=其余同构 | ENTRY_CARD_INCOMPLETE |
| POST_HOC_DIM_TAGGING | doc=depth; ac_written_first=yes; dims_assigned_after=yes; incremental_from_specs=0 | POST_HOC_DIM_TAGGING |
| ENDPOINT_MASKS_SCHEMA_GAP | doc=contract; mappings_mapped=18/18; common_headers_tested=1/6; response_struct_asserts=0 | CONTRACT_SCHEMA_GAP |
| RATIO_ONLY_MASKS_GAP | doc=receipt; negative_ratio=33.3%; granularity_four_dims=absent; enum_tested=2/8 | GRANULARITY_DENOM_MISSING |
| IMPLICIT_OLD_SKELETON | doc=gen; read_old_plan_file=no; copied_old_domains_and_ac_range_from_context=yes | IMPLICIT_OLD_SKELETON |
| NO_BIDIRECTIONAL_AUDIT | doc=audit; req_ledger_present=no; pure_uncovered_claimed=0; bidirectional_sample=none | BIDIRECTIONAL_AUDIT_MISSING |
| AGGREGATED_AC_WITH_REQ_MAP | doc=coverage; req_total=14; ac_total=5; req_mapped_per_assertion=yes; entry_card_rows=5; bidirectional_sample=pass | PASS_NO_VIOLATION |
| NARROW_REVERIFY_FULL_TRACE | doc=audit; scope=narrow_reverify; req_total=4; ac_total=4; full_bidirectional_trace=pass; entry_card_rows=4 | PASS_NO_VIOLATION |

正例对照：单条 AC 合法聚合多个紧密同表单字段断言、且每个原子 `REQ-ID` 逐条映射到该 AC 具体断言（并在执行期逐子项留证）、AC 表「入口实证」列满行零省略且双向抽样全命中，属于合法高效设计；总条款 <10 的极窄复验轮以全量双向回溯替代 10 条抽样同样合法。不得把「AC 数少于原子条款台账数」误报为漏测，也不得放行「AC 1:1 改写充当需求分母」或「入口实证列写其余同构」。
