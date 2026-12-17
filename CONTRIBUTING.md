# Contributing · 参与维护

A useful report includes the board model, client, skill version, a minimal prompt and an observable result. Remove passwords, device identifiers and private course material. Reports in Chinese or English are welcome.

## 从一个能复现的问题开始

例如，ESP32 已连接 Wi-Fi，但电脑端收不到消息。请写明开发板型号、客户端、技能版本、脱敏后的提问和实际回答。说明你希望先检查哪一步，以及如何判断它成功。不要附上 Wi-Fi 密码、令牌或学生信息。

- 修改答疑内容时，从根目录的中文源稿和 `scripts/build_skill.py` 入手。十个别名共用同一套资料。
- 修改公开网页时，先检查 `scripts/build_docs.py`。提交前查看生成文件差异。
- 新增分发文件时同步更新 `PACKAGE_FILES`。安装包只收录清单内的文件。

## Local checks · 本地验证

Use Python 3.12 in a clean checkout. These checks do not install any skills into your account.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/build_skill.py
python scripts/validate_skill.py
python scripts/build_docs.py
python scripts/validate_docs.py
git diff -- skills/ docs/
```

The validator compares package contents, checks that references survive conversion and runs isolated rebuild tests. A clean rebuild with the same toolchain should produce byte-identical ZIPs. The validator flags unexpected files in generated folders so you can inspect them before release.

提交 PR 时附上复现步骤、修复前后差异和检查结果。涉及实物时请区分实板观察、仿真结果与尚未验证的推测。
