# busshinji.jp

[ものごころ](https://github.com/s-tory/monogokoro)の公式サイト <https://busshinji.jp> のソース。

- 文章は [index.md](index.md)（正本）と、訳の [index_en.md](index_en.md)・[index_cn.md](index_cn.md)・[index_hi.md](index_hi.md)・[index_es.md](index_es.md)・[index_ar.md](index_ar.md)・[index_fr.md](index_fr.md)・[index_bn.md](index_bn.md)・[index_pt.md](index_pt.md)・[index_id.md](index_id.md)・[index_ru.md](index_ru.md)・[index_ta.md](index_ta.md)・[index_fa.md](index_fa.md)・[index_ko.md](index_ko.md)。日本語を変えたら、訳も同じコミットで揃える。直して main に push すると、GitHub Actions が HTML にして公開する。
- 訳語は [GLOSSARY.md](GLOSSARY.md) に揃える。
- AI 向けの案内は [llms.txt](llms.txt)、見た目は [template.html](template.html)。
- 手元で見る：`pip install -r requirements.txt && python build.py` のあと、`_site/index.html` を開く。
- public なので、下書きも履歴に残る。まだ出さない文章は push しない。
