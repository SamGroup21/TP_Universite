-- CONTRAINTE IMPOSE :

--  Tous les champs doivent être renseignés.
-- • Contrôler que les adresses e-mail sont toutes différentes, et
-- • comportent bien le caractère « @ ».
-- • Les ISBN doivent aussi être tous différents.
-- • Le texte d’une critique doit comporter au moins 10 caractères.


-- CREATION DES TABLES


create table Livre(
    idlivre int not null primary key,
    isbn text not null unique,
    titre text not null,
    auteur text not null

);

create table Utilisateur(
    idlogin text not null primary key,
    mdp text not null,
    email text not null unique check ( email like '%@%' )
);

create table Critique(
    idlivre int not null ,
    idlogin text not null ,
    note int not null,
    texte text not null check ( char_length(trim(texte))>=10),
    primary key (idlivre,idlogin),
    foreign key (idlivre) references Livre(idlivre),
    foreign key (idlogin) references Utilisateur(idlogin)
);

create table Possede(
    idlivre int not null ,
    idlogin text not null ,
    primary key (idlivre,idlogin),
    foreign key (idlivre) references Livre(idlivre),
    foreign key (idlogin) references Utilisateur(idlogin)
);

create table Lecture(
    idlecture int not null primary key ,
    idlivre int not null,
    idlogin text not null,
    datelecture date not null,
    foreign key (idlivre) references livre(idlivre),
    foreign key (idlogin) references Utilisateur(idlogin)
);


