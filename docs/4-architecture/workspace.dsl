workspace "Сервіс ремонту комп'ютерів" "Система для подання та керування заявками на ремонт комп'ютерів." {

    model {
        customer = person "Клієнт" "Подає заявки на ремонт комп'ютерів."
        technician = person "Технік" "Приймає заявки та виконує ремонт."

        pcRepairService = softwareSystem "Сервіс ремонту комп'ютерів" "Система для подання та керування заявками на ремонт комп'ютерів." {
            web = container "Вебзастосунок" "Надає інтерфейс для клієнтів і техніків." "HTML, CSS, JavaScript" "Browser"
            api = container "API" "Обробляє HTTP-запити, перевіряє дані та реалізує бізнес-логіку." "Python, Flask"
            db = container "База даних" "Зберігає дані клієнтів, техніків, комп'ютерів і заявок у файлі бази даних." "SQLite" "Database"
        }

        smsService = softwareSystem "SMS-сервіс" "Надсилає SMS-повідомлення користувачам." "External"

        customer -> web "Подає заявки через"
        technician -> web "Керує заявками через"
        web -> api "Надсилає запити до" "JSON/HTTP"
        api -> db "Читає та записує дані" "SQL"
        api -> smsService "Надсилає повідомлення через" "HTTPS"
    }

    views {
        systemContext pcRepairService "context" {
            include *
            autolayout tb
        }
        container pcRepairService "containers" {
            include *
            autolayout tb
        }
        styles {
            element "Person" {
                shape Person
                background #08427b
                color #ffffff
            }
            element "Software System" {
                background #1168bd
                color #ffffff
            }
            element "External" {
                background #8a8a8a
                color #ffffff
            }
            element "Container" {
                background #438dd5
                color #ffffff
            }
            element "Database" {
                shape Cylinder
            }
            element "Browser" {
                shape WebBrowser
            }
        }
    }
}
