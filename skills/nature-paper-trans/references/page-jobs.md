# 页面执行与续跑

以 [pages.py](../scripts/pages.py) 为唯一账本工具。先确认可以查看、编辑并保存页面。

以下变量均需绑定实际值：`PYTHON` 为解释器，`SCRIPT` 为脚本绝对路径，`PDF` 为源文件，`JOB` 为任务目录，`PAGES` 为原页码表达式，`PAGE` 为单页原页码，`PROMPT` 为本次实际提示词文件，`ATTEMPT_ID` 为 `reserve` 返回的调用标识，`IMAGE` 为本次工具返回图片，`OUT` 为成品 PDF 路径。

## 工作流程

### 1. 准备页面

简短说明正在处理的文件与页码范围。使用用户工作区内的任务目录，续跑复用原目录，不覆盖源 PDF 或已有成品。

```bash
"$PYTHON" "$SCRIPT" prepare --pdf "$PDF" --pages "$PAGES" --work-dir "$JOB"
"$PYTHON" "$SCRIPT" status --work-dir "$JOB"
```

`PAGES` 可为 `all` 或 `1-3,5`。默认以 240 DPI 渲染源页，保持比例、方向和完整内容。这不是生成结果的分辨率承诺。

将实际通用提示词保存为 `$JOB/generation-prompt.md`，续跑不覆盖。用户提供的固定译文或术语作为附加约束保留页码关系，不自行逐页重写模板。`reserve` 保存每次提示词快照。提交给工具的正文必须与快照一致。

### 2. 并发生成并保存

按 `status` 的有效并发额度提交，有空位时补入下一页。也可用不超过上限的并发批次。不要等待同组第一页完成才提交第二页。

每页依次执行：

1. 用可用的图像查看工具查看源页，满足本地图片编辑工具的输入要求。
2. 成功 `reserve` 后立即提交，不提前占用整个待办队列。将 `attempt_id` 与工具调用及结果绑定。
3. 使用已保存提示词调用一次宿主已授权的图像编辑工具。只传当前原始源页并设置不透明背景。使用 `image_gen` 时，`referenced_image_paths` 仅含该页。
4. 收到结果后执行 `record`，使用本次工具明确返回的图片路径或数据。内联数据可解码落盘，不从目录猜测结果。若工具返回多个候选，只取第一个可用结果，不另作择优。

```bash
"$PYTHON" "$SCRIPT" reserve --work-dir "$JOB" --page "$PAGE" --purpose initial --prompt-file "$PROMPT"
# 保存返回的 attempt_id，立即通过选定工具执行本页唯一一次生图。
"$PYTHON" "$SCRIPT" record --work-dir "$JOB" --page "$PAGE" --attempt-id "$ATTEMPT_ID" --image "$IMAGE"
```

例如用 `Promise.allSettled` 独立收集并发调用。承载调用的执行脚本必须保持存活，直到全部已提交请求收尾，单页失败不能丢弃其他结果。运行中、等待句柄或超时但结局未明，都不算确定失败。继续等待原调用。

宿主明确不支持并发时，仅将尚未提交页改为串行，不额外生图测试并发能力。服务整体不可用时停止新提交，收集已有结果。

### 3. 对照检查后合并并交付 PDF

全部已提交请求收尾、可用图片已保存后，用可用的图像查看工具查看实际采用的生成图并与源页对照。将每页实际观察记录为 JSON，例如 `{"status":"unknown","observations":["右栏公式下标无法辨读，需对照原文确认"]}`。`status` 取 `pass`、`issue` 或 `unknown`，`observations` 至少包含一条具体位置与观察。不得只为通过脚本而填写。先用 `review` 绑定该页和该图片的原始调用标识，再合并：

```bash
"$PYTHON" "$SCRIPT" review --work-dir "$JOB" --page "$PAGE" --attempt-id "$ATTEMPT_ID" --review-file "$REVIEW"
"$PYTHON" "$SCRIPT" assemble --work-dir "$JOB" --output "$OUT" --pdf-only
```

`REVIEW` 为本页实际检查 JSON 的路径。脚本要求新生成的采用图均已记录检查，并返回 `review_summary` 中的通过、问题和待确认原页码。`--pdf-only` 只控制不生成检查 Markdown，不能绕过检查记录。每页使用源 PDF 对应的页面尺寸，图片等比例居中，不裁切、拉伸、重采样或添加 OCR 层。封装后仍检查 PDF 可重开、页数、页面尺寸和嵌入图片完整性。

只有用户明确要求统一 A4 时，才在命令末尾增加 `--a4`。否则不要使用该参数。

有 `issue` 或 `unknown` 页时，在交付回复中简短列出原页码及关键问题，不把已知缺陷描述为检查通过。不自动增加生图调用。用户明确选页和更新要求后，才启动新一轮一次生图并重新合并。对照检查不能证明逐字准确，关键科学内容仍以原文为准。

## 异常与续跑

以 `task.json` 和 `status` 为依据，不手工改账本、清空次数或另建目录绕过单次上限。已有调用记录的页不再 `reserve`，包括旧任务中曾设为两次的页。历史结果和已发出的调用继续保留、收尾，但不沿用旧规则自动增加调用。

- `reserved` / 结果不明：等待或找回原结果，不重复提交。
- `failed`：已占用机会，本轮不再生图。找回原调用的真实结果时，可用原标识补录。
- `recorded`：复用原图，不覆盖。
- `recoverable_output`：图片已落盘但记录未完成，使用脚本提供的确切路径和原标识补录 `record`，不标失败、不新开调用。

确认原调用已结束且没有可用结果时：

```bash
"$PYTHON" "$SCRIPT" fail --work-dir "$JOB" --page "$PAGE" --attempt-id "$ATTEMPT_ID" --reason '已确认的失败原因'
```

有未决请求时不能交付最终 PDF。确定缺页后，可用：

```bash
"$PYTHON" "$SCRIPT" assemble --work-dir "$JOB" --output "$OUT" --allow-partial --pdf-only
```

如用户同时明确要求 A4，再增加 `--a4`。

脚本会生成标注 `partial` 的部分 PDF，并按实际包含的原页码排列。不插入英文或空白占位页，不把部分结果命名为全文。全部页面均无可用图片时，不生成空 PDF，在聊天中简短说明本次未生成可交付文件。

PDF 发布收尾中断时，按 `status` 的 `pending_assemblies` 对原路径重跑同一条 `assemble ... --pdf-only` 命令。脚本仅在待完成记录、文件内容和当前图片映射吻合时补齐。其他已有文件拒绝覆盖。重新封装或补录不增加生图次数。

用户后续明确说要更新哪些页，才启动新一轮任务，每个选中页仍只有一次机会。没有明确页码时先澄清，不根据用户未明确的猜测自动选择页面。
