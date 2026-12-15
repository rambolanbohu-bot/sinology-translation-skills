# 汉学学术翻译 Skills

本项目开源四个独立安装的中文→英文学术汉学翻译辅助 Skills，用于保留原文证据、术语分义、作者文风与独立译文审核。

**版本 1.0.0：首次开源发行。已通过本地结构检查；独立安装及功能测试尚未执行。**

| Skill | 用途 |
|---|---|
| `ste-master` | 规划书籍、章节和原文段落翻译及证据分工。 |
| `ste-author-dna` | 基于具体原文证据提取作者论证与行文特征。 |
| `ste-glossary` | 按原文字形、语境、义项整理中英术语及冲突。 |
| `ste-quality-review` | 从八个定性维度审查译文，保留缺陷及证据。 |

## 使用步骤

1. 提供**有权使用**的中文原文、版本、段落编号及翻译目标。
2. 由 `ste-master` 划分任务、明确证据与未决问题。
3. 使用 `ste-author-dna` 和 `ste-glossary` 提取**待审核**风格与术语建议。
4. 使用独立选择的翻译模型或译者产生译文候选。
5. 使用 `ste-quality-review` 对照原文独立审查，并另行核实学术准确性和出版授权。

四个 Skill 均为可独立安装的提示工作流，**不包含**私有翻译引擎、版权书籍、研究数据库、付费 API 或私有 MCP 服务。

安装见 [INSTALL.md](INSTALL.md)，测试见 [TESTING.md](TESTING.md)，贡献见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 权属与许可证

采用 [MIT 许可证](LICENSE)。Copyright (c) 2026 Lanbo Hu。
