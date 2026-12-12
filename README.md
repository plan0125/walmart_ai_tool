# walmart_ai_tool
> 跨境沃尔玛 Listing 运营辅助工具

## 项目简介
结合 Python 与大模型接口，面向跨境铺货场景，自动化完成商品文案处理，减少重复人工操作，提升 Listing 上新效率。

## 主要功能
- 批量读取商品 CSV 数据表
- 商品标题、卖点改写优化，输出合规英文文案
- 品牌词、违禁词风险筛查
- 输出格式化结果，可对接跨境平台后台

## 技术栈
Python | CSV | LLM API

## 流程说明（本次搭建记录）
1. 在本地目录使用 `git add .` 将文件加入暂存区；换行符 LF/CRLF 警告为 Windows 正常提示，不影响功能。
2. 配置 Git 全局用户名与邮箱，执行 `git commit` 生成本地版本快照并添加提交备注。
3. 在 GitHub 网页新建空公开仓库，不自动生成 README、gitignore、license，获取仓库远程地址。
4. `git remote add origin` 绑定线上仓库地址，执行 `git push -u origin master` 推送代码。
5. 通过 Git Credential Manager 跳转浏览器登录 GitHub，授权 git-ecosystem 获得仓库读写权限，完成代码上传。

## 说明
本项目仅为个人学习与业务效率工具，不包含店铺隐私数据、平台内部接口及商业机密。
