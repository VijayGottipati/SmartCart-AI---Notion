# 🛒 SmartCart AI - Automated Grocery Shopping Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Notion](https://img.shields.io/badge/Notion-Integration-black.svg)](https://notion.so)
[![Target](https://img.shields.io/badge/Target-Shopping-red.svg)](https://target.com)

> **Transform your Notion grocery lists into automated Target.com shopping carts with AI-powered translation and browser automation.**

SmartCart AI is an intelligent grocery shopping automation system that fetches your shopping list from Notion, translates it if needed, and automatically shops for you on Target.com using advanced AI agents.

## ✨ Features

- 🔗 **Notion Integration**: Seamlessly fetch grocery lists from your Notion pages
- 🌍 **Multi-language Support**: Automatic translation for Spanish, French, German, and more
- 🤖 **AI-Powered Shopping**: Intelligent item matching and cart optimization
- 🛒 **Automated Checkout**: Complete shopping process from search to payment
- 🔄 **Fallback System**: Works even when Notion is unavailable
- 🛡️ **Secure**: All API keys are safely configured as placeholders

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Chrome browser installed
- API keys for the services (see [Setup](#-setup) section)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/smartcart-ai.git
   cd smartcart-ai
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys** (see [Setup](#-setup) section)

4. **Run the system**
   ```bash
   python notion_mcp_shopping_final.py
   ```

## 🛠️ Setup

### Required API Keys

**⚠️ IMPORTANT: Replace the placeholder API keys with your actual keys before running!**

| Service | Placeholder | Get Your Key |
|---------|-------------|--------------|
| **Manus.ai** | `YOUR_MANUS_API_KEY_HERE` | [manus.im/app](https://manus.im/app) |
| **Browser Use** | `YOUR_BROWSER_USE_API_KEY_HERE` | [cloud.browser-use.com](https://cloud.browser-use.com/) |
| **DeepL** | `YOUR_DEEPL_API_KEY_HERE` | [deepl.com](https://www.deepl.com/en/translator) |
| **Dedalus Labs** | `YOUR_DEDALUS_API_KEY_HERE` | [dedaluslabs.ai](https://www.dedaluslabs.ai/) |

### Notion Configuration

1. Create a Notion page named **"grocery"** (or "Grocery")
2. Add your shopping list to this page
3. Ensure the page is accessible through your Manus account
4. The system will automatically detect and process your list

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Notion Page   │───▶│  Manus MCP API   │───▶│  SmartCart AI   │
│   (Grocery)     │    │   Integration    │    │   Processing    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                         │
                                                         ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Target.com    │◀───│  Browser Use     │◀───│  DeepL API      │
│   Shopping      │    │  Automation      │    │  Translation    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## 📁 Project Structure

```
smartcart-ai/
├── notion_mcp_shopping_final.py     # 🚀 Main entry point
├── notion_mcp_integration.py       # Notion MCP integration
├── browser_shop.py                  # Target.com automation
├── translate_grocery_list.py       # DeepL translation service
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── HOW_TO_RUN.md                   # Detailed setup guide
```

## 🔧 How It Works

1. **📋 List Fetching**: Retrieves your grocery list from Notion via Manus MCP API
2. **🌍 Language Detection**: Automatically detects the language of your list
3. **🔄 Translation**: Translates non-English lists to English using DeepL
4. **🤖 AI Processing**: Uses Dedalus Labs for shopping optimization
5. **🛒 Browser Automation**: Opens Target.com and searches for items
6. **💳 Checkout**: Adds items to cart and proceeds to payment

## 🛠️ Tech Stack

This project integrates with cutting-edge AI and automation services:

- **[Manus.ai](https://manus.im/app)** - MCP (Model Context Protocol) integration for Notion connectivity
- **[DeepL](https://www.deepl.com/en/translator)** - High-quality translation service for multilingual grocery lists
- **[Dedalus Labs](https://www.dedaluslabs.ai/)** - AI agent platform for shopping optimization
- **[Browser Use](https://cloud.browser-use.com/)** - Browser automation for Target.com shopping
- **[Notion](https://notion.so)** - Note-taking and database platform for grocery list management

### Additional Resources:
- **[Vibe Kanban](https://www.vibekanban.com/docs)** - AI coding agent orchestration platform

## 🎯 Example Usage

### Input (Notion Page)
```
Lista de Compras - Supermercado

1. Leche - 2 litros
2. Huevos - 1 docena
3. Pan - 2 barras
4. Manzanas - 1 kilo
5. Pollo - 1 kilo
```

### Output (Target.com Cart)
```
✅ Items Added to Cart:
- Organic Whole Milk (2 gallons) - $4.99
- Grade A Large Eggs (12 count) - $2.49
- Whole Wheat Bread (2 loaves) - $3.98
- Gala Apples (3 lbs) - $4.99
- Chicken Breast (2 lbs) - $8.99

Total: $25.44
```

## 🔄 Fallback System

If Notion MCP fails, the system will:
- Use sample Spanish grocery data
- Still perform translation and shopping automation
- Display the shopping list for manual use

## 🔒 Security

**This repository is safe to publish on GitHub!** All API keys have been replaced with placeholder text. Before running the system, you must replace the placeholder API keys with your actual keys.

## 🤝 Contributing

We welcome contributions! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter issues:

1. Check that your API keys are correctly configured
2. Verify your Notion page named "grocery" exists
3. Ensure your Manus Notion connector is working
4. Check the console output for specific error messages
5. Open an issue on GitHub with detailed error information

## 🙏 Acknowledgments

- [Manus.ai](https://manus.im/app) for MCP integration
- [DeepL](https://www.deepl.com/en/translator) for translation services
- [Dedalus Labs](https://www.dedaluslabs.ai/) for AI agent platform
- [Browser Use](https://cloud.browser-use.com/) for browser automation
- [Notion](https://notion.so) for the amazing note-taking platform

---

**⭐ If you found this project helpful, please give it a star on GitHub!**