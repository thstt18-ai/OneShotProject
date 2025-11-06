import asyncio
import logging
import yaml
from typing import Optional, Dict
import os

logger = logging.getLogger(__name__)

try:
    from aiogram import Bot, Dispatcher, types, Router, F
    from aiogram.filters import Command
    from aiogram.types import Message
    AIOGRAM_AVAILABLE = True
except ImportError:
    AIOGRAM_AVAILABLE = False
    logger.warning("⚠️ aiogram не установлен. Telegram функциональность будет ограничена.")


class TelegramBotController:
    """Telegram Bot для управления агентом и уведомлений"""
    
    def __init__(self, config_path='config/telegram.yaml'):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        
        bot_token = os.getenv('TELEGRAM_BOT_TOKEN', self.config.get('bot_token', ''))
        
        if not AIOGRAM_AVAILABLE:
            logger.error("❌ aiogram не установлен. Установите: pip install aiogram")
            self.bot = None
            self.dp = None
            return
        
        if not bot_token or bot_token == 'YOUR_BOT_TOKEN_FROM_BOTFATHER':
            logger.warning("⚠️ Telegram Bot Token не настроен")
            self.bot = None
            self.dp = None
            return
        
        self.bot = Bot(token=bot_token)
        self.dp = Dispatcher()
        self.router = Router()
        self.allowed_chats = self.config.get('allowed_chat_ids', [])
        self.admin_chat_id = self.config.get('admin_chat_id', 0)
        
        self.platform_manager = None
        self.payment_handler = None
        self.analytics = None
        self.ml_optimizer = None
        self.performance_monitor = None
        self.executor = None
        
        self._setup_handlers()
        self.dp.include_router(self.router)
        
        logger.info("✅ TelegramBotController v5.0 инициализирован")
    
    def set_dependencies(self, platform_manager=None, payment_handler=None, analytics=None, 
                        ml_optimizer=None, performance_monitor=None, executor=None):
        """Установить зависимости от других модулей"""
        self.platform_manager = platform_manager
        self.payment_handler = payment_handler
        self.analytics = analytics
        self.ml_optimizer = ml_optimizer
        self.performance_monitor = performance_monitor
        self.executor = executor
    
    def _setup_handlers(self):
        """Настроить команды бота"""
        
        @self.router.message(Command("start"))
        async def cmd_start(message: Message):
            if message.chat.id not in self.allowed_chats:
                await message.answer("❌ Доступ запрещен")
                return
            
            await message.answer(
                "🤖 <b>AI Earning Agent</b> запущен\n\n"
                "📊 <b>Команды:</b>\n"
                "/balance - текущие балансы\n"
                "/withdraw - вывести все средства\n"
                "/report - отчет за день\n"
                "/stats - статистика работы\n"
                "/stop - пауза выполнения\n"
                "/resume - возобновить работу\n"
                "/help - справка",
                parse_mode="HTML"
            )
        
        @self.router.message(Command("balance"))
        async def cmd_balance(message: Message):
            if message.chat.id not in self.allowed_chats:
                return
            
            try:
                if self.platform_manager:
                    balances = self.platform_manager.get_all_balances()
                    
                    text = "💰 <b>Балансы платформ:</b>\n\n"
                    total_rub = 0
                    
                    for platform, balance in balances.items():
                        text += f"• {platform}: {balance:.2f}₽\n"
                        total_rub += balance
                    
                    text += f"\n💵 <b>Всего:</b> {total_rub:.2f}₽"
                    text += f"\n💎 <b>~{total_rub / 85:.2f} USDT</b>"
                    
                    await message.answer(text, parse_mode="HTML")
                else:
                    await message.answer("⚠️ PlatformManager не инициализирован")
                    
            except Exception as e:
                logger.error(f"Ошибка команды /balance: {e}")
                await message.answer(f"❌ Ошибка: {str(e)}")
        
        @self.router.message(Command("withdraw"))
        async def cmd_withdraw(message: Message):
            if message.chat.id not in self.allowed_chats:
                return
            
            try:
                if self.payment_handler:
                    await message.answer("💸 Начинаю аварийный вывод всех средств...")
                    
                    result = self.payment_handler.force_withdraw_all()
                    
                    text = "✅ <b>Аварийный вывод завершен:</b>\n\n"
                    for platform, status in result.items():
                        icon = "✅" if status.get('success') else "❌"
                        text += f"{icon} {platform}: {status.get('message', 'н/д')}\n"
                    
                    await message.answer(text, parse_mode="HTML")
                else:
                    await message.answer("⚠️ PaymentHandler не инициализирован")
                    
            except Exception as e:
                logger.error(f"Ошибка команды /withdraw: {e}")
                await message.answer(f"❌ Ошибка: {str(e)}")
        
        @self.router.message(Command("report"))
        async def cmd_report(message: Message):
            if message.chat.id not in self.allowed_chats:
                return
            
            try:
                if self.analytics:
                    report = self.analytics.generate_daily_report()
                    
                    text = f"📊 <b>Отчет за {report['date']}</b>\n\n"
                    text += f"💰 Заработано: {report['total_earned']:.2f}₽\n"
                    text += f"💎 В USDT: {report['total_earned_usdt']:.4f}\n"
                    text += f"📤 Выводов: {report['withdrawals_count']}\n"
                    text += f"✅ Задач выполнено: {report['tasks_completed']}\n"
                    text += f"⏱ Время работы: {report['work_hours']:.1f}ч\n"
                    text += f"📈 Лучшее задание: {report['best_task']}\n"
                    
                    await message.answer(text, parse_mode="HTML")
                else:
                    await message.answer("⚠️ Analytics не инициализирован")
                    
            except Exception as e:
                logger.error(f"Ошибка команды /report: {e}")
                await message.answer(f"❌ Ошибка: {str(e)}")
        
        @self.router.message(Command("stats"))
        async def cmd_stats(message: Message):
            if message.chat.id not in self.allowed_chats:
                return
            
            await message.answer(
                "📊 <b>Статистика работы:</b>\n\n"
                "• Агент работает\n"
                "• Задания выполняются\n"
                "• Балансы отслеживаются",
                parse_mode="HTML"
            )
        
        @self.router.message(Command("optimize"))
        async def cmd_optimize(message: Message):
            """ML-рекомендация на завтра"""
            if message.chat.id not in self.allowed_chats:
                return
            
            try:
                if self.ml_optimizer:
                    recommendations = self.ml_optimizer.get_optimization_recommendations()
                    schedule = self.ml_optimizer.predict_best_schedule()
                    
                    text = "🧠 <b>ML-Оптимизация на завтра:</b>\n\n"
                    text += f"💡 {recommendations['recommendation']}\n"
                    text += f"🏆 Лучшая платформа: {recommendations['best_platform']}\n"
                    text += f"💰 Ожидаемый доход: {recommendations['expected_income']}₽/ч\n\n"
                    text += "⏰ <b>Топ-часы для работы:</b>\n"
                    
                    for i, slot in enumerate(schedule[:5], 1):
                        text += f"{i}. {slot['hour']:02d}:00 - {slot['platform']} ({slot['predicted_income']:.0f}₽)\n"
                    
                    await message.answer(text, parse_mode="HTML")
                else:
                    await message.answer("⚠️ ML-оптимизатор не инициализирован")
                    
            except Exception as e:
                logger.error(f"Ошибка команды /optimize: {e}")
                await message.answer(f"❌ Ошибка: {str(e)}")
        
        @self.router.message(Command("emergency"))
        async def cmd_emergency(message: Message):
            """Экстренная остановка и вывод всех средств"""
            if message.chat.id not in self.allowed_chats:
                return
            
            try:
                await message.answer("🚨 <b>ЭКСТРЕННЫЙ РЕЖИМ АКТИВИРОВАН</b>\n\nОстанавливаю все задания...", parse_mode="HTML")
                
                if self.executor:
                    self.executor.stop()
                
                await asyncio.sleep(2)
                await message.answer("⏸ Задания остановлены\n💸 Начинаю вывод всех средств...")
                
                if self.payment_handler:
                    result = self.payment_handler.force_withdraw_all()
                    
                    text = "✅ <b>Экстренный вывод завершен:</b>\n\n"
                    for platform, status in result.items():
                        icon = "✅" if status.get('success') else "❌"
                        text += f"{icon} {platform}: {status.get('amount', 0):.2f}₽\n"
                    
                    await message.answer(text, parse_mode="HTML")
                
                await message.answer("🛑 Система остановлена. Используйте /resume для возобновления.")
                    
            except Exception as e:
                logger.error(f"Ошибка команды /emergency: {e}")
                await message.answer(f"❌ Ошибка: {str(e)}")
        
        @self.router.message(Command("logs"))
        async def cmd_logs(message: Message):
            """Последние 10 критических ошибок"""
            if message.chat.id not in self.allowed_chats:
                return
            
            try:
                args = message.text.split()[1:] if len(message.text.split()) > 1 else []
                log_type = args[0] if args else 'all'
                
                if self.performance_monitor:
                    alerts = self.performance_monitor.get_recent_alerts(10)
                    
                    if not alerts:
                        await message.answer("✅ Нет критических ошибок")
                        return
                    
                    text = f"📋 <b>Последние алерты ({log_type}):</b>\n\n"
                    
                    for alert in alerts[-10:]:
                        level_icon = "🚨" if alert['level'] == 'CRITICAL' else "⚠️"
                        text += f"{level_icon} {alert['message']}\n"
                        text += f"   <i>{alert['timestamp']}</i>\n\n"
                    
                    await message.answer(text, parse_mode="HTML")
                else:
                    await message.answer("⚠️ PerformanceMonitor не инициализирован")
                    
            except Exception as e:
                logger.error(f"Ошибка команды /logs: {e}")
                await message.answer(f"❌ Ошибка: {str(e)}")
        
        @self.router.message(Command("scale"))
        async def cmd_scale(message: Message):
            """Добавить резервный аккаунт на платформу"""
            if message.chat.id not in self.allowed_chats:
                return
            
            await message.answer(
                "🔧 <b>Масштабирование</b>\n\n"
                "Эта функция позволит добавить резервные аккаунты.\n"
                "В текущей версии используется для планирования.\n\n"
                "Используйте dashboard.py для настройки аккаунтов.",
                parse_mode="HTML"
            )
        
        @self.router.message(Command("help"))
        async def cmd_help(message: Message):
            if message.chat.id not in self.allowed_chats:
                return
            
            await message.answer(
                "🤖 <b>AI Earning Agent - Справка</b>\n\n"
                "<b>Основные команды:</b>\n"
                "/start - запустить бота\n"
                "/balance - посмотреть балансы\n"
                "/withdraw - вывести все средства\n"
                "/report - отчет за день\n"
                "/stats - статистика\n"
                "/stop - остановить агента\n"
                "/resume - возобновить работу\n\n"
                "📝 Агент автоматически мониторит платформы и выполняет задания",
                parse_mode="HTML"
            )
    
    async def send_notification(self, text: str, chat_id: Optional[int] = None):
        """Отправить уведомление"""
        if not self.bot:
            logger.warning("⚠️ Telegram bot не инициализирован")
            return
        
        try:
            target_chat = chat_id or self.admin_chat_id
            
            if target_chat:
                await self.bot.send_message(target_chat, text, parse_mode="HTML")
                logger.info(f"✅ Уведомление отправлено в чат {target_chat}")
            else:
                logger.warning("⚠️ Chat ID не указан")
                
        except Exception as e:
            logger.error(f"❌ Ошибка отправки уведомления: {e}")
    
    def run_bot_async(self):
        """Запустить бота асинхронно в отдельном потоке"""
        if not self.bot or not self.dp:
            logger.warning("⚠️ Telegram bot не настроен, пропускаем запуск")
            return
        
        import threading
        
        def start():
            try:
                asyncio.run(self.dp.start_polling(self.bot))
            except Exception as e:
                logger.error(f"❌ Ошибка запуска бота: {e}")
        
        thread = threading.Thread(target=start, daemon=True)
        thread.start()
        logger.info("🤖 Telegram Bot запущен в фоновом режиме")
    
    async def shutdown(self):
        """Остановить бота"""
        if self.bot:
            await self.bot.session.close()
            logger.info("✅ Telegram Bot остановлен")
