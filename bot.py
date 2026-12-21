from datetime import datetime
import os

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
from dotenv import load_dotenv

from database import (
    create_table,
    add_task, get_tasks, delete_task,
    add_lesson, get_lessons, delete_lesson,
    add_exam, get_exams, delete_exam,
    add_announcement, get_announcements,
    delete_announcement
)

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))


def main_menu():
    return ReplyKeyboardMarkup(
        [
            ["📚 Dərs cədvəli", "📝 İmtahanlar"],
            ["➕ Tapşırıq əlavə et", "📋 Tapşırıqlarım"],
            ["🗑 Tapşırıq sil", "📢 Elanlar"],
            ["ℹ️ Kömək"]
        ],
        resize_keyboard=True
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()

    await update.message.reply_text(
        "Salam! 🎓 University Assistant-a xoş gəlmisən!",
        reply_markup=main_menu()
    )


async def menu_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    text = update.message.text
    user_id = update.effective_user.id
    state = context.user_data
    is_admin = ADMIN_ID != 0 and user_id == ADMIN_ID

    if text == "🔙 Ana menyu":
        await start(update, context)
        return

    if text == "❌ Ləğv et":
        state.clear()
        await update.message.reply_text(
            "Əməliyyat ləğv edildi.",
            reply_markup=main_menu()
        )
        return

    # Elan əlavə etmək və silmək
    if state.get("announcement_step"):
        if not is_admin:
            state.clear()
            await update.message.reply_text("İcazən yoxdur.")
            return

        step = state["announcement_step"]

        if step == "title":
            state["announcement_title"] = text
            state["announcement_step"] = "content"
            await update.message.reply_text("Elanın mətnini yaz:")

        elif step == "content":
            add_announcement(
                state["announcement_title"],
                text,
                datetime.now().strftime("%d.%m.%Y %H:%M")
            )
            state.clear()
            await update.message.reply_text(
                "✅ Elan yadda saxlanıldı."
            )

        elif step == "delete":
            try:
                announcement_id = int(text)
            except ValueError:
                await update.message.reply_text("ID-ni rəqəmlə yaz.")
                return

            deleted = delete_announcement(announcement_id)
            state.clear()

            await update.message.reply_text(
                "✅ Elan silindi." if deleted
                else "Bu ID ilə elan tapılmadı."
            )

        return

    # İmtahan əlavə etmək və silmək
    if state.get("exam_step"):
        step = state["exam_step"]

        if step == "subject":
            state["exam_subject"] = text
            state["exam_step"] = "date"
            await update.message.reply_text(
                "İmtahanın tarixini yaz (GG.AA.İİİİ):"
            )

        elif step == "date":
            try:
                date = datetime.strptime(text, "%d.%m.%Y")
                if date.date() < datetime.now().date():
                    await update.message.reply_text(
                        "Keçmiş tarix seçə bilməzsən."
                    )
                    return
            except ValueError:
                await update.message.reply_text(
                    "Tarix düzgün deyil. Məsələn: 25.12.2026"
                )
                return

            state["exam_date"] = text
            state["exam_step"] = "time"
            await update.message.reply_text(
                "İmtahanın saatını yaz (məsələn, 09:00):"
            )

        elif step == "time":
            try:
                datetime.strptime(text, "%H:%M")
            except ValueError:
                await update.message.reply_text(
                    "Saat düzgün deyil. Məsələn: 09:00"
                )
                return

            add_exam(
                user_id,
                state["exam_subject"],
                state["exam_date"],
                text
            )
            state.clear()
            await update.message.reply_text(
                "✅ İmtahan yadda saxlanıldı!"
            )

        elif step == "delete":
            try:
                exam_id = int(text)
            except ValueError:
                await update.message.reply_text("ID-ni rəqəmlə yaz.")
                return

            deleted = delete_exam(exam_id, user_id)
            state.clear()
            await update.message.reply_text(
                "✅ İmtahan silindi." if deleted
                else "Bu ID ilə imtahan tapılmadı."
            )

        return

    # Dərs əlavə etmək və silmək
    if state.get("lesson_step"):
        step = state["lesson_step"]

        if step == "day":
            state["lesson_day"] = text
            state["lesson_step"] = "subject"
            await update.message.reply_text("Fənnin adını yaz:")

        elif step == "subject":
            state["lesson_subject"] = text
            state["lesson_step"] = "time"
            await update.message.reply_text(
                "Dərsin saatını yaz (məsələn, 09:00):"
            )

        elif step == "time":
            try:
                datetime.strptime(text, "%H:%M")
            except ValueError:
                await update.message.reply_text(
                    "Saatı düzgün yaz. Məsələn: 09:00"
                )
                return

            add_lesson(
                user_id,
                state["lesson_day"],
                state["lesson_subject"],
                text
            )
            state.clear()
            await update.message.reply_text(
                "✅ Dərs yadda saxlanıldı."
            )

        elif step == "delete":
            try:
                lesson_id = int(text)
            except ValueError:
                await update.message.reply_text("ID-ni rəqəmlə yaz.")
                return

            deleted = delete_lesson(lesson_id, user_id)
            state.clear()
            await update.message.reply_text(
                "✅ Dərs silindi." if deleted
                else "Bu ID ilə dərs tapılmadı."
            )

        return

    # Tapşırığın adını almaq
    if state.get("waiting_for_title"):
        state["task_title"] = text
        state["waiting_for_title"] = False
        state["waiting_for_deadline"] = True

        await update.message.reply_text(
            "Son tarixi daxil et (GG.AA.İİİİ):"
        )
        return

    # Tapşırığın son tarixini almaq
    if state.get("waiting_for_deadline"):
        try:
            deadline = datetime.strptime(text, "%d.%m.%Y")

            if deadline.date() < datetime.now().date():
                await update.message.reply_text(
                    "Keçmiş tarix seçə bilməzsən."
                )
                return

            add_task(user_id, state["task_title"], text)
            state.clear()
            await update.message.reply_text(
                "✅ Tapşırıq yadda saxlanıldı!"
            )
        except ValueError:
            await update.message.reply_text(
                "Tarix düzgün deyil. Məsələn: 25.12.2026"
            )
        return

    # Tapşırıq silmək
    if state.get("waiting_for_delete"):
        try:
            task_id = int(text)
        except ValueError:
            await update.message.reply_text("ID-ni rəqəmlə yaz.")
            return

        deleted = delete_task(task_id, user_id)
        state.clear()
        await update.message.reply_text(
            "✅ Tapşırıq silindi." if deleted
            else "Bu ID ilə tapşırıq tapılmadı."
        )
        return

    # Tapşırıq menyusu
    if text == "➕ Tapşırıq əlavə et":
        state.clear()
        state["waiting_for_title"] = True
        await update.message.reply_text("Tapşırığın adını yaz:")

    elif text == "📋 Tapşırıqlarım":
        tasks = get_tasks(user_id)

        if not tasks:
            await update.message.reply_text("Hələ tapşırığın yoxdur.")
        else:
            answer = "📋 Tapşırıqların:\n\n"
            for task in tasks:
                answer += (
                    f"ID: {task[0]}\n"
                    f"📝 {task[1]}\n"
                    f"📅 Son tarix: {task[2] or 'Qeyd edilməyib'}\n\n"
                )
            await update.message.reply_text(answer)

    elif text == "🗑 Tapşırıq sil":
        state.clear()
        state["waiting_for_delete"] = True
        await update.message.reply_text(
            "Silmək istədiyin tapşırığın ID-sini yaz:"
        )

    # Dərs cədvəli menyusu
    elif text == "📚 Dərs cədvəli":
        menu = ReplyKeyboardMarkup(
            [
                ["📋 Dərslərim", "➕ Dərs əlavə et"],
                ["🗑 Dərs sil", "🔙 Ana menyu"]
            ],
            resize_keyboard=True
        )
        await update.message.reply_text(
            "Dərs cədvəli:", reply_markup=menu
        )

    elif text == "📋 Dərslərim":
        lessons = get_lessons(user_id)

        if not lessons:
            await update.message.reply_text(
                "Hələ dərs əlavə etməmisən."
            )
        else:
            answer = "📚 Dərs cədvəlin:\n\n"
            for lesson in lessons:
                answer += (
                    f"ID: {lesson[0]}\n"
                    f"📅 Gün: {lesson[1]}\n"
                    f"📖 Fənn: {lesson[2]}\n"
                    f"🕒 Saat: {lesson[3]}\n\n"
                )
            await update.message.reply_text(answer)

    elif text == "➕ Dərs əlavə et":
        state.clear()
        state["lesson_step"] = "day"
        await update.message.reply_text("Həftənin gününü yaz:")

    elif text == "🗑 Dərs sil":
        state.clear()
        state["lesson_step"] = "delete"
        await update.message.reply_text("Dərsin ID nömrəsini yaz:")

    # İmtahanlar menyusu
    elif text == "📝 İmtahanlar":
        menu = ReplyKeyboardMarkup(
            [
                ["📋 İmtahanlarım", "➕ İmtahan əlavə et"],
                ["🗑 İmtahan sil", "🔙 Ana menyu"]
            ],
            resize_keyboard=True
        )
        await update.message.reply_text(
            "📝 İmtahanlar bölməsi:", reply_markup=menu
        )

    elif text == "📋 İmtahanlarım":
        exams = get_exams(user_id)

        if not exams:
            await update.message.reply_text(
                "Hələ imtahan əlavə etməmisən."
            )
        else:
            answer = "📝 İmtahanların:\n\n"
            for exam in exams:
                answer += (
                    f"ID: {exam[0]}\n"
                    f"📚 Fənn: {exam[1]}\n"
                    f"📅 Tarix: {exam[2]}\n"
                    f"🕒 Saat: {exam[3]}\n\n"
                )
            await update.message.reply_text(answer)

    elif text == "➕ İmtahan əlavə et":
        state.clear()
        state["exam_step"] = "subject"
        await update.message.reply_text("Fənnin adını yaz:")

    elif text == "🗑 İmtahan sil":
        state.clear()
        state["exam_step"] = "delete"
        await update.message.reply_text("İmtahanın ID-sini yaz:")

    # YENİ: Elanlar menyusu
    elif text == "📢 Elanlar":
        keyboard = [["📋 Elanlara bax"]]

        if is_admin:
            keyboard.append(
                ["➕ Elan əlavə et", "🗑 Elan sil"]
            )

        keyboard.append(["🔙 Ana menyu"])

        await update.message.reply_text(
            "📢 Elanlar bölməsi:",
            reply_markup=ReplyKeyboardMarkup(
                keyboard, resize_keyboard=True
            )
        )

    elif text == "📋 Elanlara bax":
        announcements = get_announcements()

        if not announcements:
            await update.message.reply_text(
                "Hazırda yeni elan yoxdur."
            )
        else:
            for item in announcements:
                await update.message.reply_text(
                    f"📢 Elan #{item[0]}\n"
                    f"📌 {item[1]}\n\n"
                    f"{item[2]}\n\n"
                    f"📅 {item[3]}"
                )

    elif text == "➕ Elan əlavə et":
        if not is_admin:
            await update.message.reply_text("İcazən yoxdur.")
            return

        state.clear()
        state["announcement_step"] = "title"
        await update.message.reply_text("Elanın başlığını yaz:")

    elif text == "🗑 Elan sil":
        if not is_admin:
            await update.message.reply_text("İcazən yoxdur.")
            return

        state.clear()
        state["announcement_step"] = "delete"
        await update.message.reply_text("Elanın ID-sini yaz:")

    # Kömək
    elif text == "ℹ️ Kömək":
        await update.message.reply_text(
            "Menyudan istədiyin bölməni seç. "
            "Əməliyyatı dayandırmaq üçün ❌ Ləğv et yaz."
        )

    else:
        await update.message.reply_text(
            "Zəhmət olmasa menyudan seçim et."
        )


def main():
    create_table()

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, menu_handler)
    )

    print("University Assistant is running!")
    app.run_polling()


if __name__ == "__main__":
    main()