# Activity Diagram: Estimate yearly charges

```mermaid
flowchart TD
    start([Start]) --> open[Open the Estimate page]
    open --> logged{Logged in?}
    logged -- No --> login[Go to Log in page] --> open
    logged -- Yes --> fill[Fill age, sex, BMI, children, smoker, region]
    fill --> submit[Press Estimate and save]
    submit --> valid{All inputs valid?}
    valid -- No --> err[Show clear error, save nothing] --> fill
    valid -- Yes --> predictStep[Run the saved model]
    predictStep --> save[Save the estimate with the user id]
    save --> extras[Build what-ifs, similar people and typical range]
    extras --> show[Show the estimate page]
    show --> again{Another estimate?}
    again -- Yes --> fill
    again -- No --> stop([End])
```
