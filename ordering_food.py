PlaceOrder()
    IF order == "Chicken Joy" THEN
        ConfirmOrder()
    ELSE
        IF order == "Happy Meal" THEN
            ConfirmOrder()
        ELSE
            Go to ConfirmOrder()
        ENDIF
    ENDIF

    AskAdditionalOrder()
    
    IF additionalOrder == True THEN
        ConfirmOrder()
    ENDIF
    
    DispatchOrder()
END
