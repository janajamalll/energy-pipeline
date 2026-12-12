# TP1 and TP2 - Answers

Name: Jana AL Jamal
M2 SID - Processus Data

Github repository:
https://github.com/janajamalll/energy-pipeline


# TP1
## Partie 1 
# 1,3 
The relationship is U-shaped. Electricity consumption is higher when it is very cold or very hot and lower when temperatures are moderate, probably because of heating and air conditioning.

The shape of the plots stays the same, but the consumption values become much smaller because they are divided by 1000 every time the cell is executed.

### Question 1

- The file paths are specific to the author's computer
- Some imported libraries are not installed
- The notebook depends on the order in which cells are executed
- Running the same cell twice can change the results.
- The code is not organized into functions
- There are no automatic tests to check the results
- Some values and settings are directly written in the code

### Q2
If the author had sent me only the notebook, i wouldn't know which libraries and versions to install and the notebook would fail because seaborn is missing, and i would have to install the missing libraries myself, which could cause version problems if the versions are not compatible.

### Q3
Using / is better because Windows and Linux use different separators, so we don't have to worry about that when running the code on another computer.

Also, path and data_dir are Path objects, not strings, so using + would give an error. Using path.parent also allows us to get the folder instead of the file itself.

### Q4
If we receive a value in real time and later receive a corrected value for the same timestamp, the notebook might keep the old one because it keeps the first row. The new function keeps the corrected one because it has a higher priority. So in this situation, the notebook would be wrong.

### Q5
It solves the problem we had in step 1 when running the same cell several times changed the results. By using a copy, we don't modify the original data, so we can run the function multiple times and still get the same result.

### Find out what validate="one_to_one" protects you from

It checks that each timestamp appears only once in both tables. If there are duplicates, it gives an error instead of creating extra rows when joining the tables.

Using local time could cause problems because some hours can be missing or repeated when the clocks change. For example, two different measurements could have the same timestamp and our function could remove one of them thinking it's a duplicate. This could also affect the hourly averages and the join with the weather data. Using UTC avoids these problems because there is no change between summer and winter time.

## TP2



### Question 1

- Données temps réel: recent data that has not been fully verified yet.
- Données consolidées: data that has been checked and corrected but can still be updated.
- Données définitives: final data that has been fully verified.

For a report, the most reliable data is the definitive data because it has already been checked and corrected.

### Question 2

The most recent weather measurements may not yet be
available because they have not been collected or
published.

The line df.dropna(subset=["temperature_c"]) in
clean_weather removes rows with missing temperature values.

### Question 3

If the range is too narrow, some values that are actually correct could be considered as errors. But if it is too wide, we might not detect some abnormal consumption values because they would still be inside the range.

### Question 4

With strict=True, we only accept the columns defined in our schema. So if the API adds a new column or changes the name of an existing one, the validation will fail. This helps us detect changes in the structure of the data.

### Question 5

With CSV, we lost the original type of the columns, for example the timestamp was read as text. With Parquet, we can see that the timestamp is still a datetime with the UTC timezone, so we don't have to convert it again.

### Question 6

For example, if we get very few rows after joining the two tables, it could mean that the timestamps didn't match and we lost a lot of data during the join.

### Question 7

We keep the new row because the old value is not necessarily the most accurate. It could have been a donnée temps réel that was corrected later and became a donnée consolidée or définitive.


## TP3

### Question 1

I think it's better to use --locked on the server because we want to run the project with the same library versions we used before. if not, the server might install different versions and the code might not work the same way

### Question 2

- The paths used in the notebook were specific to our computer and so the server wouldn't be able to find the files
- Some libraries, like seaborn, were missing and the server would not know which libraries or versions to install

### Question 3

GitHub Actions ran the tests automatically when we pushed our changes. It showed us that something was wrong before merging, so we could fix it without affecting main.

### Question 4

Thanks to idempotence, we can run the pipeline multiple times without getting duplicate data. We take 10 days instead of just one because the data from previous days might have been modified or corrected.

### Question 5

There is no point in creating a commit if nothing has changed. It would just add unnecessary commits to the history.

### Question 6

- Git keeps previous versions of the files, so the repository would take up more and more space.
- If we have a lot of data that changes frequently, pushing and pulling would take more time.

### Question 7

Even if we delete the file, the key can still be found in the previous commits because Git keeps the history. The only solution is to disable the old key and create a new one.

## TP4

### Question 1

In July, France is 2 hours ahead of UTC, so the UTC day ends at 2 am the next day in France. If we don't convert the time, we could have some hours in the wrong day and get a wrong peak hour.

### Question 2

The total energy would be too low since we are missing some hours of consumption. The average consumption would not necessarily change much.

### Question 3

The electricity produced in the region is not necessarily consumed in the same region because electricity can be imported and exported. We should put a small note next to this KPI in the dashboard to avoid confusion.

### Exercise A - Test 3

The fourth day is not taken into account because its temperature is above 15°C. We only use cold days to calculate the thermosensitivity.

### Question 4

If we use today's consumption, we are basically giving the answer to the model when in reality we don't know this value yet when making the prediction. This is data leakage.

### Question 5

Days from the same week can be very similar. If we randomly split the data the model could be tested on days similar to the ones it already saw during training so the scores could be higher than they should be

### Question 6

If we calculate the threshold on all the data we would also use information from the test set but this information is supposed to be unknown during training

### Case to examine

The test period goes from June to October so it doesn't include winter when consumption is higher because of the heating. There is no high demand days in the test set, so we can't properly evaluate the model. 
That's why we need a longer test period.

### Question 7

We keep the baseline to have something to compare our models with and see if they actually perform better than a simple model.

### Question 8

I think temperature has a big influence because people consume more electricity when it is cold. So the problem is probably not that difficult. A more difficult task would be to predict high-demand days a week in advance.

### Question 9

Since our data is updated regularly, we might not have the same training and test periods or the same threshold later. We save these values to know under which conditions each model was trained and to compare the results.

### Exercise D

No it's a different run because we trained the models again, wee still have Random Forest as the best model, but MLflow saved it as a new version

### Question 10

We don't have labels since we are doing unsupervised learning so we can't calculate an F1 score and we don't use a test set here

- Silhouette: tells us if the clusters are well separated (higher is better)
- Davies-Bouldin: measures how compact and separated the clusters are (lower is better).
- Stability: checks if we get similar groups when we run the algorithm several times (higher is better)
- Smallest cluster: checks if there are enough days in each group

### Question 11

Even if the silhouette score is good  stability of 0.4 means that we don't get the same groups every time we run, so the results are not really reliable.

### Question 12

No, having the best score doesn't mean that the groups are the most useful.
For example 4 clusters could help us understand more types of days than 2 clusters, it is up to the domain expert to decide which grouping is more useful.

### Exercise F - k=2

Cluster 0 mainly contains days from the colder months, while cluster 1 contains days from the warmer months

The weekday/weekend proportions are almost the same in both clusters, so the groups seem to be more related to the season.

Cluster 0 has a more balanced look with an evening peak, while cluster 1 has lower consumption during the night and a higher peak around midday

I would name them:
- Cluster 0: Cold season days
- Cluster 1: warm season days

### Exercise F - k=4

- Cluster 0: mostly summer days with a peak around midday
- Cluster 1: mostly weekends
- Cluster 2: mostly winter days with a peak in the evening
- Cluster 3: mostly weekdays in spring and autumn

I would choose k=4 because it gives us more information about the different types of days. With k=2, we mainly see the difference between seasons, but with k=4 we can also see weekends from working days. I think this would be more useful even if the silhouette score is lower.


### Exercise G

I added GaussianMixture as a second clustering algorithm and tested it with the same number of clusters as KMeans.KMeans with k=2 still gives the best silhouette score.



If the algorithm doesn't have a predict method, we can't directly assign a new day to an existing cluster. We would need to run the clustering again or find another way to assign the new day.

With GaussianMixture we don't have this problem because it has a predict method like KMeans.


## TP5

### Question 1
Il faut vérifier les dates d'entraînement et de test pour voir si les données sont toujours représentatives, le seuil utilisé pour définir une journée de forte demande et les métriques pour voir si les performances du modèle ont diminué.

### Question 2
On peut charger ce fichier car c'est nous qui avons entraîné et exporté le modèle depuis MLflow. Par contre, si le fichier vient d'une source inconnue, son chargement peut être dangereux car il peut exécuter du code malveillant.

### Q3
Sans le paramètre ttl, les anciennes données pourraient rester en cache meme apres la mise à jour quotidienne.
L'utilisateur risquerait donc de voir les anciennes données au lieu des nouvelles.

### Q4
Cela permet de séparer les calculs de l'interface et de tester les fonctions indépendamment de Streamlit. Si on change d'outil pour l'application, on pourra réutiliser les mêmes fonctions sans réécrire les calculs.


### Q5
Le code, les données et les modèles exportés sont récupérés directement depuis le dépôt GitHub. Les bibliothèques sont installées avec uv sync à partir des fichiers pyproject.toml et uv.lock, ce qui permet de recréer l'environnement sans avoir besoin des fichiers locaux du projet original.

## TP6

### Q1
Si on compare avec les 30 jours précédents, on risque de détecter du drift chaque automne à cause de la baisse naturelle des températures. Si on compare avec tout l'historique, on mélange les différentes saisons. Comparer la même période de l'année précédente permet de limiter l'effet de la saisonnalité.

### Q2
La température moyenne est de 11,71 degreeC contre 10,05 degreeC l'année précédente, soit une différence de 1,66 degreeC

Cela ne signifie pas que le pipeline est défaillant, car cette différence peut être liée aux conditions météorologiques

Concernant le modèle, on ne peut pas savoir s'il est toujours aussi performant sans l'évaluer sur les données récentes


### Q3
Le drift ne bloque pas le workflow car un changement dans les données peut être naturel et ne signifie pas forcément qu'il y a une erreur. Par contre, les données anciennes ou incomplètes peuvent rendre les résultats incorrects. On pourrait rendre le drift bloquant s'il entraîne une baisse importante des performances du modèle.


### Q4
Sans préciser la méthode, Evidently utilise le test de Kolmogorov-Smirnov, qui retourne une p-value. Avec ce test, le drift est détecté lorsque la p-value est inférieure au seuil, contrairement à Wasserstein. La condition `value > threshold` donnerait donc un résultat incorrect.

### Exercise B
C'est le controe de complétude qui détecte le probleme, car il manque 72 heures, soit 10 % des données. Le controle de fraîcheur ne détecte rien puisque la dernière donnée est toujours récente

### Q5
Sans `if: always()`, le rapport HTML ne serait pas sauvegardé et le fichier JSON ne serait pas mis à jour en cas d'échec. On aurait donc moins d'informations pour comprendre le problème.


### Q6
c'est le responsable du workflow qui reçoit la notification. Pour informer tout le groupe on pourrait envoyer une alerte sur un canal partagé, par exemple Teams

### Exercice c
Sur les 30 derniers jours la précision est passée de 97,44 % à 66,67 % et le recall de 80,85 % à 50 %. Le modèle est alors moins performant sur cette période cela pourrait être lié aux changements observés dans les données


### Exercice D
La proportion du cluster 0 est passée de 93,10 % à 79,31 %, tandis que celle du cluster 1 est passée de 6,90 % à 20,69 %. On observe plus de journées avec un profil de consommation de saison chaude que sur la même période l'année précédente. Cela peut être lié aux températures plus élevees