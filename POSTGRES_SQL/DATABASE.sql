create table utilisateur (
    id_utilisateur text primary key not null,
    email text unique not null
);

create table liste (
    id_liste int not null primary key,
    nom text not null,
    id_utilisateur text,
    foreign key (id_utilisateur) references utilisateur
);

create table contient(
    id_utilisateur text not null ,
    id_liste int not null,
    primary key (id_utilisateur,id_liste),
    foreign key (id_utilisateur) references utilisateur,
    foreign key (id_liste) references liste
);

create table message(
    id_message int primary key not null ,
    heureMsg timestamp not null,
    texteMsg text not null,
    id_utilisateur text not null,
    foreign key (id_utilisateur) references utilisateur
);

create table destinataire(
    id_liste int not null,
    id_message int not null ,
    primary key (id_liste,id_message),
    foreign key (id_liste) references liste,
    foreign key (id_message) references  message
);

insert into utilisateur
values
('samuel','samuel20@)gmail.com'),
('leilla','leilla@gmail.com');

insert into liste
values
(1,'samuel','famille'),
(2,'leilla','amis');

insert into contient
values
('leilla',2),
('samuel',1);

insert into message
values
(3,'2026-11-26 12:02:56','salut samuel','leilla'),
(4,'2026-11-26 12:02:56','salue leilla','samuel');

insert into destinataire
values
(2,3),
(1,4);


alter table liste add column nom text not null ;

select  * from utilisateur


-- FESTIVAL

-- CREATION ET REQUETE :

create table Groupe(
    idGroupe int not null  primary key,
    nom text not null,
    contact text,
    montantCachet numeric
);

create table Style(
    idStyle int not null primary key ,
    style text not null
);

create table Joue(
    idStyle int not null,
    idGroupe int not null,
    primary key(idStyle,idGroupe),
    foreign key (idStyle) references Style,
    foreign key (idGroupe) references Groupe
);

create table Festival(
    idFestival int not null primary key ,
    nom text not null,
    tarifEntree numeric,
    dateDebut date,
    dateFin date,
    entreesVendues int
);

create table Horaire(
    idGroupe int not null,
    idFestival int not null,
    primary key (idGroupe,idFestival),
    foreign key (idGroupe) references Groupe,
    foreign key (idFestival) references Festival,
    horaire timestamp
);

create table Salle(
    idSalle int not null  primary key,
    nom text not null,
    adresse text,
    gpsLatitude float,
    gpsLongitude float,
    nbPlaces int,
    tarif numeric
);

-- ajout de la colonne telephone(il a ete oublie lors de l'insertion de données
alter table salle
add column telephone text;

-- ajout du cle  etranger idsalle dans la tables festival
alter table festival
add column idSalle int references salle(idsalle);


-- Requete a

-- select festival.nom,Horaire.horaire
-- from Horaire
-- join festival on Festival.idFestival = Horaire.idFestival
-- order by Horaire asc;

SELECT g.nom AS groupe, h.horaire
FROM Horaire h
JOIN Groupe g ON h.idGroupe = g.idGroupe
JOIN Festival f ON h.idFestival = f.idFestival
WHERE f.nom = 'M-rockfestival' -- ou WHERE f.idFestival = 7
ORDER BY h.horaire ASC;


-- requete b

select  Groupe.idGroupe,nom,contact,montantCachet,Style.idStyle,style
from Groupe
join joue on Groupe.idGroupe = joue.idGroupe
join Style on joue.idStyle = Style.idStyle
where Style = 'Rock';

-- requete c

select groupe.nom,festival.nom,Horaire.horaire
from Horaire
join groupe on Horaire.idGroupe = Groupe.idGroupe
join festival on Festival.idFestival = Horaire.idFestival
where Groupe.nom = 'IO'
order by Horaire asc;

-- requete d

select Groupe.nom,count(*) as nb_fois_programmer
from Groupe
join horaire on Groupe.idGroupe = Horaire.idGroupe
group by Groupe.nom;


-- requete e

select distinct Style.style,Festival.nom
from festival
join horaire on Festival.idFestival = Horaire.idFestival
join Groupe on horaire.idGroupe = Groupe.idGroupe
join  joue on Groupe.idGroupe = joue.idGroupe
join style on joue.idStyle = style.idStyle
where festival.nom = 'M-rockfestival';


-- requete f



-- requete g

select Festival.nom,Festival.tarifEntree*Salle.nbPlaces as prixTotal_Prevu,Festival.tarifEntree*Festival.entreesVendues as prixTotal_recu
from Festival
join salle on Festival.idsalle = salle.idSalle



-- requete h


-- requete i




-- REQUETE POUR INSERTION DES DONNEES :


insert into groupe
values
(1,'IO',07856791,1500),
(2,'Wave back',06756754,900),
(3,'Groove Garden',05679953,1200);

insert into Style
values
(4,'Rock'),
(5,'Pop'),
(6,'Jazz');

insert into style
values
(11,'Hip-Pop'),
(12,'Reggea');

insert into joue
values
(4,1),
(5,1),
(6,1),
(4,2),
(5,2),
(6,2),
(4,3),
(5,3),
(6,3);

insert into joue
values
(12,1),
(12,2),
(11,3),
(11,2);




insert into salle
values
(8,'Jaures','Avenue Jean Jaures 59600,Maubeuge',20.21,5.82,400,2500,07855426);

insert into salle
values
(10,'Domaine du chant d Eole','Grand Route 50700 Quevy',50.38,3.96,800,3800,065220500);

insert into festival
values
(7,'M-rockfestival',10.00,'2027-04-24','2027-04-25',320,8);

insert into festival
values
(9,'M-MusicJazz',15,'2027-09-10','2027-09-11',576,10);

insert into festival
values
(13,'Tour-Yayz',50,'2028-01-01','2028-01-02');

insert into horaire
values
(1,7,'2027-04-24 18:00:00'),
(2,7,'2027-04-24 20:00:00'),
(3,7,'2027-04-24 22:30:00');

insert into horaire
values
(1,9,'2027-09-10 20:00:00'),
(2,9,'2027-09-10 22:30:00');




