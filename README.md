SonarQube, варіант 5 (аналіз тексту)



Програма на Python рахує слова, речення і середню довжину слова.



Запуск SonarQube:

docker run -d --name sonarqube -p 9000:9000 sonarqube:community



Аналіз (токен береться зі змінної SONAR\_TOKEN):

docker run --rm -e SONAR\_HOST\_URL="http://host.docker.internal:9000" -e SONAR\_TOKEN -v "${PWD}:/usr/src" sonarsource/sonar-scanner-cli

