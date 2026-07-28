# 可用联网数据源清单

联网检索（学术脉络前向链、例证扩展等）只能使用本清单中的数据源，并严格遵守备注中的请求频率。清单之外的网站（包括 Google Scholar、Semantic Scholar）经用户确认前不得使用。

| 数据源 | 端点 | 备注 |
| --- | --- | --- |
| OpenAlex | api.openalex.org | 约 10 次/秒、10 万次/天；URL 带 mailto= 进优先池 |
| Europe PMC | ebi.ac.uk/europepmc/webservices/rest | 无 key；OA 论文可拿全文 XML |
| Crossref | api.crossref.org | 无 key；带 mailto= 进 polite pool 更稳 |
| bioRxiv / medRxiv | api.biorxiv.org | 同一个 API，路径里区分库；PDF 直下 |
| arXiv | export.arxiv.org/api/query | 无 key；建议 ≤1 次/3 秒 |
| Unpaywall | api.unpaywall.org/v2/{doi} | 不用申请，但 URL 必须带 ?email=你的邮箱；约 10 万次/天 |
| UniProt | rest.uniprot.org | 无 key |
| RCSB PDB | data.rcsb.org | REST + GraphQL，无 key |
| PubChem | pubchem.ncbi.nlm.nih.gov/rest/pug | 无 key；建议 ≤5 次/秒 |
| ChEMBL | ebi.ac.uk/chembl/api/data | 无 key |
| KEGG | rest.kegg.jp | 无 key，但仅限学术用途（商用需订阅） |

使用规则：

- 学术脉络前向链查被引优先用 OpenAlex，Crossref 补充；例证扩展按主题选用 UniProt / RCSB PDB / PubChem / ChEMBL / KEGG / Europe PMC。
- 需要 mailto= 或 email= 参数时使用用户邮箱；不知道时询问用户，不要编造。
- Semantic Scholar 待用户 API key 就绪并明确确认后，再加入本清单。
