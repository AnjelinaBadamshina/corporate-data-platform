# Отчет об учебном инциденте

## Компонент

Grafana

## Описание инцидента

Веб-интерфейс Grafana стал недоступен.

## Наблюдаемые симптомы

После выполнения команды docker compose stop grafana веб-интерфейс по адресу http://localhost:3000 перестал открываться. Контейнер перешёл в состояние Exited (0).

## Результаты диагностики

Команда docker compose ps -a grafana показала статус Exited (0) 5 seconds ago. Команда docker compose logs --tail=30 grafana показала записи уровня info module stopped и All modules stopped. Ошибок ERROR в журнале нет. Команда docker compose exec db pg_isready -U corporate_user -d corporate показала accepting connections.

## Установленная причина

Контейнер corporate-grafana был остановлен командой docker compose stop grafana.

## Действия по восстановлению

Выполнена команда docker compose start grafana.

## Результат повторной проверки

Команда docker compose ps grafana показала статус Up 5 seconds. Веб-интерфейс http://localhost:3000 открылся. Dashboard Corporate Data Platform Overview доступен. Панели и источник данных сохранились.

## Выводы

Симптом это внешнее проявление неисправности. В данном случае симптом это недоступность веб-интерфейса. Причина это остановленный контейнер Grafana. Причина найдена командой docker compose ps -a grafana. Восстановление подтверждено командой docker compose ps grafana и открытием веб-интерфейса. Остановка Grafana не повлияла на PostgreSQL, потому что Grafana является клиентом базы данных, а не обязательным компонентом её работы.