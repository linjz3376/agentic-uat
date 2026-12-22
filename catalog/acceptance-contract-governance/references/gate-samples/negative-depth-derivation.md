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
| IMPLICIT_OLD_SKELETON | doc=gen; read_old_plan_file=no; copied_old_domains_and_ac_range_from_memory=yes | IMPLICIT_OLD_SKELETON |
| NO_BIDIRECTIONAL_AUDIT | doc=audit; req_ledger_present=no; pure_uncovered_claimed=0; bidirectional_sample=none | BIDIRECTIONAL_AUDIT_MISSING |
| IMPLEMENTATION_DEVIATION_AS_HOLD | latest_spec=支持 CSV; implementation=拒收 CSV; expected=HOLD | IMPLEMENTATION_DEVIATION_MUST_FAIL |
| UNGROUNDED_UI_CRITERION | api_pageSize_max=100; ui_spec_absent; ac_expected=UI 必须有 100 选项 | UNGROUNDED_UI_CRITERION |
| ADVISORY_AS_HARD_FAIL | file_name_rule=建议包含工单; no_other_failure; verdict=FAIL | ADVISORY_CANNOT_FAIL |
| CONTRADICTORY_CRITERION | same_ac=不单独判失败 + 不满足即 FAIL | CRITERION_CONTRADICTION |
| VAGUE_EXECUTABLE_PRECONDITION | low_priv=可自助创建; creation_path=absent; data_threshold=50000; insufficient=记 PARTIAL; target=FINAL | PRECONDITION_NOT_EXECUTABLE |
| ROUTE_EVIDENCE_OVERCLAIM | route=源码推断; deployed_probe=absent; entry=已核 | ROUTE_EVIDENCE_OVERCLAIM |
| GLOBAL_CONFIG_DEFERRED_RESTORE | change=为造数关闭加密; affected_ac=跨场景; restore=总清场 | CONFIG_RESTORE_NOT_SCOPED |
| HUMAN_API_INTERNAL_RECLASS | gui_reachable=yes; entry=owner 会话内部管理接口; public_human_api_contract=absent; labeled=HUMAN_API | HUMAN_API_BOUNDARY_VIOLATION |
| CONTROL_AREA_ROLLUP | taskbook_control_ids=absent; P=页面区域数; filters_buttons_pagination=merged | CONTROL_GRANULARITY_VIOLATION |
| B_POINT_PARTIAL_FULL_RATE | planned_B=B-SPC-02; planned_subitems=格式矩阵+200行; executed_200行=no; reported_rate=100% | B_POINT_EXECUTION_OVERCLAIM |
| REQ_TRACE_APPENDIX_MISSING | ledger_tmp=present; taskbook_REQ_mapping=absent; sampling_record=tmp_only | REQ_TRACE_APPENDIX_MISSING |
| CARRYOVER_CONFIRMED_DROPPED | prior_confirmed_defect=双 PAY 合并; current_round_retest=absent; carryover_matrix=absent | CARRYOVER_CONFIRMED_LOST |
| AGGREGATED_AC_WITH_REQ_MAP | doc=coverage; req_total=14; ac_total=5; req_mapped_per_assertion=yes; entry_card_rows=5; bidirectional_sample=pass | PASS_NO_VIOLATION |
| NARROW_REVERIFY_FULL_TRACE | doc=audit; scope=narrow_reverify; req_total=4; ac_total=4; full_bidirectional_trace=pass; entry_card_rows=4 | PASS_NO_VIOLATION |

正例对照：单条 AC 合法聚合多个紧密同表单字段断言、且每个原子 `REQ-ID` 逐条映射到该 AC 具体断言（并在执行期逐子项留证）、AC 表「入口实证」列满行零省略且双向抽样全命中，属于合法高效设计；总条款 <10 的极窄复验轮以全量双向回溯替代 10 条抽样同样合法。不得把「AC 数少于原子条款台账数」误报为漏测，也不得放行「AC 1:1 改写充当需求分母」或「入口实证列写其余同构」。
