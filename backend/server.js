const express = require('express')
const app = express()
const port = 3000
const bodyParser = require('body-parser');
const fs = require('fs');
var cors = require('cors')
app.use(cors())
// parse application/x-www-form-urlencoded
// app.use(bodyParser.urlencoded({ extended: false }));
 
// parse application/json
app.use(bodyParser.urlencoded({
  limit: "50mb",
  extended: false
}));
app.use(bodyParser.json({limit: "50mb"}));

var tempArr = []

const uploadImage = async (req, res, next) => {
    //console.log(`Upload Image`)
    try {
        // to declare some path to store your converted image
        const counter = req.body.counter;
        const path = './frames/image_'+counter+'.png'
        const imgdata = req.body.base64image;
        
        // to convert base64 format into random filename
        const base64Data = imgdata.replace(/^data:([A-Za-z-+/]+);base64,/, '');
        
        fs.writeFileSync(path, base64Data,  {encoding: 'base64'});

        if(counter%3 === 0){
          //console.log("next")
          tempArr.push(`image_${counter}.png`)
          req.body.filesdata = tempArr.toString()

          next()
        } else {
          tempArr.push(`image_${counter}.png`)
          //return res.send("done");
          return res.json({ res: 'done' })
        }
        
    } catch (e) {
        //console.log(e)
        next(e);
    }
}
app.post('/upload/image', uploadImage, triggerScript)

function triggerScript(req, res, next){

    var spawn = require("child_process").spawn; 
    var process = spawn('python',["./script_dumbell.py", req.body.filesdata] ); 
    tempArr = []
  
    // Takes stdout data from script which executed 
    // with arguments and send this data to res object 
    process.stdout.on('data', function(data) { 
        // console.log("Proceess data >> ", data.toString())
        let data1 = data.toString()
        //res.end( {"resp": data.toString().trim()} )
        return res.json({ res: data1.trim() })
        
    }) 
    // process.stdout.on("end", (data) => {
    //   // send response here
     
    // }); 
}
// app.post('/check/dumbell', triggerScript)

app.get('/', (req, res) => {
  res.send('Hello World!')
})
app.listen(port, () => console.log(`Example app listening on port ${port}!`))