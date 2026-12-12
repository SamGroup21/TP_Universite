-- Jeux de test inserer de mon choix


insert into livre
values
(1,'978-2-1234-5678-9','booklive','Jansen'),
(2,'978-2-1234-5678-6','l amour','Katheline'),
(3,'978-2-1234-5678-8','la colere','Angelina');

insert into utilisateur
values
('Samuel','samuel1234','samuel20@gmail.com'),
('Claude','claude1234','claude@gmail.com'),
('Mario','mario1234','mario@1234');

insert into critique
values
(1,'Samuel',12,'j ai beaucoup aimé le libvre  il est troop fascinant'),
(1,'Claude',6,'j ai pas aimer du tout on dirait une histoire d amour'),
(2,'Claude',14,'ce livre est vrt  incroyable son histoire est touchant'),
(2,'Mario',10,'il est moyenne j ai aime mais pas trop il manque quelque houmur');


insert into possede
values
(1,'Samuel'),
(1,'Claude'),
(2,'Claude'),
(3,'Samuel'),
(3,'Mario');

insert into lecture
values
(4,1,'Samuel','2020-02-12'),
(5,1,'Claude','2024-06-18'),
(6,2,'Mario','2016-05-8');

-- REQUETE A

select livre.idlivre,titre,auteur
from livre
join lecture on livre.idlivre=lecture.idlivre
join utilisateur on lecture.idlogin=utilisateur.idlogin
where utilisateur.idlogin='Mario'
group by livre.idlivre,titre,auteur
having count(*)<=1;

-- REQUETE B



