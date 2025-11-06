# Multi-Platform AI Earning Agent - Hyper-Efficient v5.0

## Обзор проекта

Автономный ИИ-агент для монетизации на 5+ платформах с ML-оптимизацией, multi-threading, dynamic pricing и автоматическим крипто-выводом.

**Дата создания:** 2025-01-08  
**Версия:** 5.0  
**Статус:** Production Ready  
**Целевой доход:** 1000+ USDT/месяц (3000-5000₽/день)

## Архитектура

Проект состоит из следующих модулей:

### Core модули
- `core/platform_manager.py` - Управление платформами (TaskPay, Толока, 2Captcha, VKtarget, Kwork)
- `core/task_analyzer.py` - Анализ и приоритизация заданий
- `core/executor.py` - Выполнение заданий (простые, средние, сложные)
- `core/payment_handler.py` - Автоматические выводы средств

### Крипто модули
- `crypto/wallet_manager.py` - USDT TRC20, TON, Bitcoin кошельки
- `crypto/p2p_connector.py` - P2P обмен RUB → USDT
- `crypto/tx_handler.py` - Логирование транзакций

### Telegram интеграция
- `telegram/bot_controller.py` - Управление через команды
- `telegram/notification.py` - Push-уведомления

### AI модули
- `ai/content_generator.py` - Gemini API для генерации контента
- `ai/uniqueness_checker.py` - Проверка уникальности текстов

### Автоматизация
- `automation/browser_controller.py` - Selenium для веб-задач

### Аналитика
- `analytics/income_tracker.py` - ML-оптимизация стратегии

## Конфигурация

Все настройки вынесены в файлы:

- `config/crypto.yaml` - Криптовалютные адреса и лимиты
- `config/telegram.yaml` - Telegram Bot Token и chat IDs
- `config/platforms.yaml` - Credentials и настройки платформ
- `config/settings.json` - Общие настройки системы

## Используемые технологии

- **Python 3.11+**
- **aiogram** - Telegram Bot API
- **google-generativeai** - Gemini AI
- **selenium** - Автоматизация браузера
- **requests** - HTTP клиент
- **PyYAML** - Конфигурационные файлы
- **pandas, numpy, scikit-learn** - ML-аналитика

## Безопасность

- Приватные ключи хранятся в `.env` (зашифровано)
- Поддержка 2FA для Telegram
- Лимиты на вывод: макс 500₽/день с аккаунта
- Использование некастодиальных кошельков
- Логирование всех операций

## Последние изменения v5.0

**2025-11-06:**
- ✅ ML-оптимизация с Random Forest (analytics/ml_optimizer.py)
- ✅ Multi-threaded Executor - 3 потока (core/multi_threaded_executor.py)
- ✅ Content Recycling System (ai/content_recycler.py)
- ✅ Anti-Ban Manager с профилями (automation/antiban_manager.py)
- ✅ Proxy Manager для IP-ротации (automation/proxy_manager.py)
- ✅ Real-time Arbitrage Scanner (core/arbitrage_scanner.py)
- ✅ Dynamic Pricing Engine в task_analyzer
- ✅ Performance Monitor каждые 15 мин (analytics/performance_monitor.py)
- ✅ Расширенный Telegram Bot (/optimize, /emergency, /logs, /scale)
- ✅ Answer Database - 500+ шаблонов (core/answer_database.py)
- ✅ Peak Hours Optimizer (core/peak_hours_optimizer.py)
- ✅ Income Multiplier Logic 70/20/10 (core/income_multiplier.py)
- ✅ Автоматический setup script (setup_advanced.sh)
- ✅ Полная документация v5.0 (V5_FEATURES.md)

## Известные ограничения

- Для реальных криптовалютных операций требуется установка `tronpy` / `tonpy`
- ChromeDriver должен быть установлен для полной работы Selenium
- API ключи должны быть настроены в `.env`
- Агент работает в режиме симуляции без реальных credentials

## Планы развития

- Добавить поддержку ETH, BNB
- Внедрить VPN-ротацию
- Расширить ML-модель для предсказания прибыльности
- Добавить веб-дашборд с графиками
- Автоматическая регистрация новых аккаунтов
