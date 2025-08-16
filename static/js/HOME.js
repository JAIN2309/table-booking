
var header= document.getElementById("header");
            var ms= document.getElementById("DOG");
            var m3= document.getElementById("CAT");
            var mx= document.getElementById("FISH");
            var my= document.getElementById("BIRDS");

            ms.onclick=function(){
                header.style.backgroundImage="url('/static/images/HOME_DOG.jpeg')";
                model.innerHTML="Dogs do speak, but only to those who know how to listen.";
            }
            m3.onclick=function(){
                header.style.backgroundImage="url('/static/images/HOME_CAT.jpeg')";
                model.innerHTML="What greater gift than the love of a cat?";
            }
            mx.onclick=function(){
                header.style.backgroundImage="url('/static/images/HOME_FISH.jpg')";
                model.innerHTML="Fish are friends But not Food!";
            }
            my.onclick=function(){
                header.style.backgroundImage="url('/static/images/HOME_BIRD.jpg')";
                model.innerHTML="Wherever there are birds, there is hope.";
            }