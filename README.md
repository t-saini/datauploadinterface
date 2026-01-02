# Expanding the number of upload fields

The code currently utiliyzes
```
dbc.Stack(
    [create_upload_field("Upload", "upload-data", button_text="Data"),
        create_upload_field("Upload", "upload-secondary", button_text="Secondary")], 
        direction="horizontal", gap=3
        )
```
by adding more entries within the list, additional upload fields with unique upload IDs will be generated. 

However if you want the fields to be vertically stacked instead of horizontally, either removing the `direction` argument or setting `direction` argument to `vertical` will do the trick. 