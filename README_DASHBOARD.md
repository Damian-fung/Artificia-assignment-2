# 圖像數據集統計面板

## 功能說明

這是一個交互式網頁儀表板，用於展示狗種分類數據集的統計信息。

### 主要功能

1. **統計卡片**
   - 已分類圖像數量
   - 原始圖像數量
   - 來源網站數量
   - 爬取頁數

2. **三個標籤頁面**
   - **已分類圖像**: 展示所有分類圖像，帶有分頁功能
   - **狗種統計**: 各狗種的數量統計
   - **詳細信息**: 數據處理流程說明

3. **分頁功能**
   - 每頁顯示 12 張圖像
   - 前後翻頁按鈕
   - 頁碼直接跳轉
   - 頁數信息顯示

4. **性能優化**
   - 懶加載（Lazy Loading）圖像
   - 響應式設計
   - 平滑動畫效果
   - 損壞圖像自動顯示佔位符

## 文件說明

- `stats.html` - 主要的儀表板網頁
- `image_list.json` - 自動生成的圖像列表（JSON 格式）
- `generate_image_list.py` - 用於掃描並生成圖像列表的 Python 腳本

## 使用方法

### 使用 HTTP 服務器

```bash
# Python 3
python -m http.server 8000

# Node.js
npx -y http-server --port 8000

# Live Server (VS Code 擴展)
# 右鍵點擊 stats.html，選擇 "Open with Live Server"
```

然後用瀏覽器打開 `http://localhost:8000/stats.html`

## 更新圖像列表

如果添加或刪除了分類圖像，需要重新生成圖像列表：

```bash
python generate_image_list.py
```

然後刷新瀏覽器頁面即可看到更新。

## 當前統計數據

- **已分類圖像**: 34 張
- **狗種類別**:
  - 柯基: 24 張
  - 拉不拉多: 10 張

## 瀏覽器兼容性

支持所有現代瀏覽器：
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Opera 76+

## 功能特點

✨ **視覺設計**
- 現代化紫色漸變背景
- 卡片式佈局
- 平滑的懸停效果

📱 **響應式設計**
- 桌面版本
- 平板版本
- 手機版本

⚡ **性能優化**
- 圖像懶加載
- CSS 優化
- 最小化 JavaScript

🎯 **用戶體驗**
- 直觀的分頁導航
- 清晰的數據展示
- 損壞圖像的優雅降級

## 故障排除

### 圖像無法加載

1. 確保 `classified/dog/` 目錄中有圖像文件
2. 運行 `python generate_image_list.py` 更新圖像列表
3. 刷新瀏覽器頁面

### 無法連接到服務器

1. 檢查端口 8000 是否被佔用
2. 嘗試更改端口：編輯 `serve.py` 中的 `PORT` 變量
3. 確保已在項目目錄中運行服務器

### JSON 文件無法加載

1. 確保 `image_list.json` 文件存在
2. 檢查文件編碼是否為 UTF-8
3. 運行服務器而不是直接打開文件（解決 CORS 問題）

### 錯誤: ENOENT: no such file or directory, lstat 'saved_models/classifier_model'

如果你在啟動應用或運行腳本時遇到類似錯誤，這表示項目期望一個名為 `saved_models/classifier_model` 的目錄（通常包含 `model.json` 與權重二進制文件），但實際上不存在。解決方法：

1. 如果你有訓練好的模型，請將模型文件放到 `saved_models/classifier_model/` 下（`model.json`, `weight-*.bin`）。
2. 如果你沒有訓練好的模型，運行下面的腳本來建立一個占位的目錄（會複製 `saved_models/base_model` 作為占位）：

```bash
python scripts/ensure_classifier_model.py
```

3. 或者在 Windows 上使用: `start_dashboard.bat`，它會在啟動服務器前自動跑上面的腳本。

這樣可以避免在代碼嘗試訪問 `saved_models/classifier_model` 目錄時出現 `ENOENT` 錯誤。如果你的流程需要一個真正的訓練模型，請用真實模型替換占位文件。

## 開發和自定義

### 修改每頁圖像數量

編輯 `stats.html` 中的 JavaScript：

```javascript
const imagesPerPage = 12;  // 改為所需的數量
```

### 自定義顏色方案

編輯 CSS 中的顏色變量：

```css
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

### 添加更多標籤頁面

1. 在 HTML 中添加新的標籤按鈕和內容區域
2. 更新 `switchTab()` 函數以處理新標籤

## 許可證

本項目用於教育目的。

---

最後更新: 2025-12-13
