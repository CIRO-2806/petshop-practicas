use petshop;
CREATE TABLE empleado
(
  id INT auto_increment NOT NULL,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  dni INT NOT NULL,
  telefono INT NOT NULL,
  turno CHAR NOT NULL,
  email INT NOT NULL,
  idUsuario INT NOT NULL,
  PRIMARY KEY (id)
);

CREATE TABLE categoria
(
  id INT auto_increment NOT NULL,
  descripcion_ VARCHAR(100) NOT NULL,
  PRIMARY KEY (id)
);

CREATE TABLE stock
(
  id INT auto_increment NOT NULL,
  nombre VARCHAR(100) NOT NULL,
  descripcion VARCHAR(100) NOT NULL,
  cantidad INT NOT NULL,
  codigo INT NOT NULL,
  precioUnitario INT NOT NULL,
  idCategoria INT NOT NULL,
  PRIMARY KEY (id),
  FOREIGN KEY (idCategoria) REFERENCES categoria(id)
);

CREATE TABLE cliente
(
  id INT auto_increment NOT NULL,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  telefono INT NOT NULL,
  dni INT NOT NULL,
  PRIMARY KEY (id)
);

CREATE TABLE factura
(
  id INT auto_increment NOT NULL,
  idEmpleado INT NOT NULL,
  idCliente INT NOT NULL,
  PRIMARY KEY (id),
  FOREIGN KEY (idEmpleado) REFERENCES empleado(id),
  FOREIGN KEY (idCliente) REFERENCES cliente(id)
);

CREATE TABLE ventaProducto
(
  id INT auto_increment NOT NULL,
  cantidad INT NOT NULL,
  idProducto INT NOT NULL,
  idFactura INT NOT NULL,
  PRIMARY KEY (id),
  FOREIGN KEY (idProducto) REFERENCES stock(id),
  FOREIGN KEY (idFactura) REFERENCES factura(id)
);

CREATE TABLE pedido
(
  id INT auto_increment NOT NULL,
  fechaEntrega DATE NOT NULL,
  estado INT NOT NULL,
  idFactura INT NOT NULL,
  PRIMARY KEY (id),
  FOREIGN KEY (idFactura) REFERENCES factura(id)
);

CREATE TABLE rol
(
  id INT auto_increment NOT NULL,
  descripcion VARCHAR(100) NOT NULL,
  PRIMARY KEY (id)
);

CREATE TABLE usuario
(
  id INT auto_increment NOT NULL,
  username VARCHAR(100) NOT NULL,
  contraseña VARCHAR(100) NOT NULL,
  idEmpleado INT NOT NULL,
  idRol INT NOT NULL,
  PRIMARY KEY (id)
);

select * from usuario;
INSERT INTO rol(descripcion) VALUES ("Gerente");
INSERT INTO rol(descripcion) VALUES("Cajero");
INSERT INTO rol(descripcion) VALUES("Vendedor");
DELETE FROM usuario where usuario.id = 2; 