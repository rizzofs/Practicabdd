"""
=====================================================
EJEMPLO: SISTEMA DE FACTURACIÓN - ENFOQUE ORIENTADO A OBJETOS
=====================================================
Este archivo muestra la implementación orientada a objetos
con clases que encapsulan datos y comportamiento
"""

from datetime import datetime, date
from typing import List, Optional, Dict, Any
from decimal import Decimal
from enum import Enum
import json


class EstadoFactura(Enum):
    """Estados posibles de una factura"""
    PENDIENTE = "PENDIENTE"
    PAGADA = "PAGADA"
    VENCIDA = "VENCIDA"
    CANCELADA = "CANCELADA"


class MetodoPago(Enum):
    """Métodos de pago disponibles"""
    EFECTIVO = "EFECTIVO"
    TARJETA = "TARJETA"
    TRANSFERENCIA = "TRANSFERENCIA"
    CHEQUE = "CHEQUE"


class TipoDireccion(Enum):
    """Tipos de dirección"""
    FACTURACION = "FACTURACION"
    ENVIO = "ENVIO"
    PRINCIPAL = "PRINCIPAL"


class Direccion:
    """Clase que representa una dirección"""
    
    def __init__(self, calle: str, numero: str, ciudad: str, 
                 codigo_postal: str, provincia: str, 
                 tipo: TipoDireccion = TipoDireccion.PRINCIPAL,
                 pais: str = "Argentina"):
        self.calle = calle
        self.numero = numero
        self.ciudad = ciudad
        self.codigo_postal = codigo_postal
        self.provincia = provincia
        self.tipo = tipo
        self.pais = pais
        self.activa = True
    
    def __str__(self):
        return f"{self.calle} {self.numero}, {self.ciudad}, {self.provincia}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte la dirección a diccionario"""
        return {
            "calle": self.calle,
            "numero": self.numero,
            "ciudad": self.ciudad,
            "codigo_postal": self.codigo_postal,
            "provincia": self.provincia,
            "tipo": self.tipo.value,
            "pais": self.pais,
            "activa": self.activa
        }


class Cliente:
    """Clase que representa un cliente"""
    
    def __init__(self, nombre: str, apellido: str, email: str, 
                 telefono: str = None, id_cliente: int = None):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.telefono = telefono
        self.fecha_registro = date.today()
        self.activo = True
        self.direcciones: List[Direccion] = []
        self.facturas: List['Factura'] = []
    
    def agregar_direccion(self, direccion: Direccion):
        """Agrega una dirección al cliente"""
        self.direcciones.append(direccion)
    
    def obtener_direccion_principal(self) -> Optional[Direccion]:
        """Obtiene la dirección principal del cliente"""
        for direccion in self.direcciones:
            if direccion.tipo == TipoDireccion.PRINCIPAL and direccion.activa:
                return direccion
        return None
    
    def calcular_total_compras(self) -> Decimal:
        """Calcula el total de compras del cliente"""
        return sum(factura.total for factura in self.facturas if factura.estado != EstadoFactura.CANCELADA)
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.email})"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el cliente a diccionario"""
        return {
            "id_cliente": self.id_cliente,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "email": self.email,
            "telefono": self.telefono,
            "fecha_registro": self.fecha_registro.isoformat(),
            "activo": self.activo,
            "direcciones": [dir.to_dict() for dir in self.direcciones],
            "total_compras": float(self.calcular_total_compras())
        }


class Producto:
    """Clase que representa un producto"""
    
    def __init__(self, codigo: str, descripcion: str, precio: Decimal, 
                 stock: int = 0, categoria: str = None, id_producto: int = None):
        self.id_producto = id_producto
        self.codigo = codigo
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock
        self.categoria = categoria
        self.activo = True
    
    def verificar_stock(self, cantidad: int) -> bool:
        """Verifica si hay stock suficiente"""
        return self.stock >= cantidad
    
    def reducir_stock(self, cantidad: int):
        """Reduce el stock del producto"""
        if self.verificar_stock(cantidad):
            self.stock -= cantidad
        else:
            raise ValueError(f"Stock insuficiente. Disponible: {self.stock}, Solicitado: {cantidad}")
    
    def __str__(self):
        return f"{self.codigo} - {self.descripcion} (${self.precio})"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el producto a diccionario"""
        return {
            "id_producto": self.id_producto,
            "codigo": self.codigo,
            "descripcion": self.descripcion,
            "precio": float(self.precio),
            "stock": self.stock,
            "categoria": self.categoria,
            "activo": self.activo
        }


class DetalleFactura:
    """Clase que representa un detalle de factura"""
    
    def __init__(self, producto: Producto, cantidad: int, 
                 precio_unitario: Decimal = None, descuento: Decimal = Decimal('0')):
        self.producto = producto
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario or producto.precio
        self.descuento = descuento
        self.subtotal = self.calcular_subtotal()
        self.impuesto = self.calcular_impuesto()
    
    def calcular_subtotal(self) -> Decimal:
        """Calcula el subtotal del detalle"""
        subtotal = (self.precio_unitario * self.cantidad) - self.descuento
        return subtotal
    
    def calcular_impuesto(self, tasa: Decimal = Decimal('0.21')) -> Decimal:
        """Calcula el impuesto (IVA 21%)"""
        return self.subtotal * tasa
    
    def __str__(self):
        return f"{self.cantidad}x {self.producto.descripcion} = ${self.subtotal}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el detalle a diccionario"""
        return {
            "producto": self.producto.to_dict(),
            "cantidad": self.cantidad,
            "precio_unitario": float(self.precio_unitario),
            "descuento": float(self.descuento),
            "subtotal": float(self.subtotal),
            "impuesto": float(self.impuesto)
        }


class Pago:
    """Clase que representa un pago"""
    
    def __init__(self, monto: Decimal, fecha_pago: date, 
                 metodo: MetodoPago, numero_comprobante: str = None,
                 observaciones: str = None):
        self.monto = monto
        self.fecha_pago = fecha_pago
        self.metodo = metodo
        self.numero_comprobante = numero_comprobante
        self.observaciones = observaciones
        self.fecha_creacion = datetime.now()
    
    def __str__(self):
        return f"${self.monto} - {self.metodo.value} ({self.fecha_pago})"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el pago a diccionario"""
        return {
            "monto": float(self.monto),
            "fecha_pago": self.fecha_pago.isoformat(),
            "metodo": self.metodo.value,
            "numero_comprobante": self.numero_comprobante,
            "observaciones": self.observaciones,
            "fecha_creacion": self.fecha_creacion.isoformat()
        }


class Factura:
    """Clase que representa una factura"""
    
    def __init__(self, numero_factura: str, cliente: Cliente, 
                 fecha_factura: date = None, fecha_vencimiento: date = None,
                 observaciones: str = None, id_factura: int = None):
        self.id_factura = id_factura
        self.numero_factura = numero_factura
        self.cliente = cliente
        self.fecha_factura = fecha_factura or date.today()
        self.fecha_vencimiento = fecha_vencimiento
        self.observaciones = observaciones
        self.estado = EstadoFactura.PENDIENTE
        self.detalles: List[DetalleFactura] = []
        self.pagos: List[Pago] = []
        self.fecha_creacion = datetime.now()
        self.fecha_modificacion = datetime.now()
        
        # Agregar la factura al cliente
        cliente.facturas.append(self)
    
    def agregar_detalle(self, detalle: DetalleFactura):
        """Agrega un detalle a la factura"""
        # Verificar stock antes de agregar
        if not detalle.producto.verificar_stock(detalle.cantidad):
            raise ValueError(f"Stock insuficiente para {detalle.producto.descripcion}")
        
        self.detalles.append(detalle)
        self.actualizar_totales()
        self.fecha_modificacion = datetime.now()
    
    def agregar_producto(self, producto: Producto, cantidad: int, 
                        precio_unitario: Decimal = None, descuento: Decimal = Decimal('0')):
        """Agrega un producto a la factura"""
        detalle = DetalleFactura(producto, cantidad, precio_unitario, descuento)
        self.agregar_detalle(detalle)
    
    def actualizar_totales(self):
        """Actualiza los totales de la factura"""
        self.subtotal = sum(detalle.subtotal for detalle in self.detalles)
        self.impuesto = sum(detalle.impuesto for detalle in self.detalles)
        self.total = self.subtotal + self.impuesto
    
    def procesar_pago(self, pago: Pago):
        """Procesa un pago para la factura"""
        total_pagado = sum(p.monto for p in self.pagos)
        
        if total_pagado + pago.monto > self.total:
            raise ValueError("El monto del pago excede el total de la factura")
        
        self.pagos.append(pago)
        
        # Actualizar estado si está completamente pagada
        if total_pagado + pago.monto >= self.total:
            self.estado = EstadoFactura.PAGADA
        
        self.fecha_modificacion = datetime.now()
    
    def verificar_vencimiento(self):
        """Verifica si la factura está vencida"""
        if self.fecha_vencimiento and date.today() > self.fecha_vencimiento:
            if self.estado == EstadoFactura.PENDIENTE:
                self.estado = EstadoFactura.VENCIDA
                return True
        return False
    
    def obtener_saldo_pendiente(self) -> Decimal:
        """Obtiene el saldo pendiente de pago"""
        total_pagado = sum(pago.monto for pago in self.pagos)
        return self.total - total_pagado
    
    def __str__(self):
        return f"Factura {self.numero_factura} - {self.cliente} - ${self.total}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte la factura a diccionario"""
        return {
            "id_factura": self.id_factura,
            "numero_factura": self.numero_factura,
            "cliente": self.cliente.to_dict(),
            "fecha_factura": self.fecha_factura.isoformat(),
            "fecha_vencimiento": self.fecha_vencimiento.isoformat() if self.fecha_vencimiento else None,
            "observaciones": self.observaciones,
            "estado": self.estado.value,
            "subtotal": float(self.subtotal),
            "impuesto": float(self.impuesto),
            "total": float(self.total),
            "detalles": [detalle.to_dict() for detalle in self.detalles],
            "pagos": [pago.to_dict() for pago in self.pagos],
            "saldo_pendiente": float(self.obtener_saldo_pendiente()),
            "fecha_creacion": self.fecha_creacion.isoformat(),
            "fecha_modificacion": self.fecha_modificacion.isoformat()
        }


class SistemaFacturacion:
    """Clase principal que maneja el sistema de facturación"""
    
    def __init__(self):
        self.clientes: List[Cliente] = []
        self.productos: List[Producto] = []
        self.facturas: List[Factura] = []
        self.contador_facturas = 1
    
    def agregar_cliente(self, cliente: Cliente):
        """Agrega un cliente al sistema"""
        cliente.id_cliente = len(self.clientes) + 1
        self.clientes.append(cliente)
    
    def agregar_producto(self, producto: Producto):
        """Agrega un producto al sistema"""
        producto.id_producto = len(self.productos) + 1
        self.productos.append(producto)
    
    def crear_factura(self, cliente: Cliente, fecha_vencimiento: date = None, 
                     observaciones: str = None) -> Factura:
        """Crea una nueva factura"""
        numero_factura = f"FAC-2024-{self.contador_facturas:03d}"
        factura = Factura(numero_factura, cliente, fecha_vencimiento=fecha_vencimiento, 
                         observaciones=observaciones)
        factura.id_factura = len(self.facturas) + 1
        self.facturas.append(factura)
        self.contador_facturas += 1
        return factura
    
    def buscar_cliente_por_email(self, email: str) -> Optional[Cliente]:
        """Busca un cliente por email"""
        for cliente in self.clientes:
            if cliente.email == email:
                return cliente
        return None
    
    def buscar_producto_por_codigo(self, codigo: str) -> Optional[Producto]:
        """Busca un producto por código"""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None
    
    def obtener_facturas_pendientes(self) -> List[Factura]:
        """Obtiene todas las facturas pendientes"""
        return [f for f in self.facturas if f.estado == EstadoFactura.PENDIENTE]
    
    def obtener_facturas_vencidas(self) -> List[Factura]:
        """Obtiene todas las facturas vencidas"""
        facturas_vencidas = []
        for factura in self.facturas:
            if factura.verificar_vencimiento():
                facturas_vencidas.append(factura)
        return facturas_vencidas
    
    def generar_reporte_ventas(self) -> Dict[str, Any]:
        """Genera un reporte de ventas"""
        total_ventas = sum(f.total for f in self.facturas if f.estado != EstadoFactura.CANCELADA)
        facturas_pagadas = len([f for f in self.facturas if f.estado == EstadoFactura.PAGADA])
        facturas_pendientes = len([f for f in self.facturas if f.estado == EstadoFactura.PENDIENTE])
        
        return {
            "total_ventas": float(total_ventas),
            "cantidad_facturas": len(self.facturas),
            "facturas_pagadas": facturas_pagadas,
            "facturas_pendientes": facturas_pendientes,
            "promedio_factura": float(total_ventas / len(self.facturas)) if self.facturas else 0
        }
    
    def exportar_datos(self) -> str:
        """Exporta todos los datos del sistema a JSON"""
        datos = {
            "clientes": [cliente.to_dict() for cliente in self.clientes],
            "productos": [producto.to_dict() for producto in self.productos],
            "facturas": [factura.to_dict() for factura in self.facturas],
            "reporte": self.generar_reporte_ventas()
        }
        return json.dumps(datos, indent=2, ensure_ascii=False)


# =====================================================
# EJEMPLO DE USO DEL SISTEMA
# =====================================================

def ejemplo_uso_sistema():
    """Función que demuestra el uso del sistema"""
    
    # Crear sistema
    sistema = SistemaFacturacion()
    
    # Crear clientes
    cliente1 = Cliente("Juan", "Pérez", "juan.perez@email.com", "11-1234-5678")
    cliente2 = Cliente("María", "González", "maria.gonzalez@email.com", "11-2345-6789")
    
    # Agregar direcciones
    direccion1 = Direccion("Av. Corrientes", "1234", "Buenos Aires", "1043", "CABA")
    cliente1.agregar_direccion(direccion1)
    
    direccion2 = Direccion("Calle Florida", "567", "Buenos Aires", "1005", "CABA")
    cliente2.agregar_direccion(direccion2)
    
    # Agregar clientes al sistema
    sistema.agregar_cliente(cliente1)
    sistema.agregar_cliente(cliente2)
    
    # Crear productos
    producto1 = Producto("PROD001", "Laptop Dell Inspiron 15", Decimal('850000.00'), 10, "Informática")
    producto2 = Producto("PROD002", "Mouse Inalámbrico Logitech", Decimal('15000.00'), 50, "Informática")
    producto3 = Producto("PROD003", "Teclado Mecánico RGB", Decimal('45000.00'), 25, "Informática")
    
    # Agregar productos al sistema
    sistema.agregar_producto(producto1)
    sistema.agregar_producto(producto2)
    sistema.agregar_producto(producto3)
    
    # Crear factura para cliente1
    factura1 = sistema.crear_factura(cliente1, observaciones="Venta de equipos informáticos")
    factura1.agregar_producto(producto1, 1)  # 1 laptop
    
    # Crear factura para cliente2
    factura2 = sistema.crear_factura(cliente2, observaciones="Accesorios informáticos")
    factura2.agregar_producto(producto2, 2)  # 2 mouses
    factura2.agregar_producto(producto3, 1)  # 1 teclado
    
    # Procesar pago para factura1
    pago1 = Pago(Decimal('1028500.00'), date.today(), MetodoPago.TRANSFERENCIA, "TRF-2024-001")
    factura1.procesar_pago(pago1)
    
    # Mostrar información
    print("=== SISTEMA DE FACTURACIÓN - ENFOQUE ORIENTADO A OBJETOS ===\n")
    
    print("Clientes registrados:")
    for cliente in sistema.clientes:
        print(f"- {cliente}")
        print(f"  Dirección: {cliente.obtener_direccion_principal()}")
        print(f"  Total compras: ${cliente.calcular_total_compras()}")
    
    print(f"\nProductos disponibles:")
    for producto in sistema.productos:
        print(f"- {producto}")
    
    print(f"\nFacturas creadas:")
    for factura in sistema.facturas:
        print(f"- {factura}")
        print(f"  Estado: {factura.estado.value}")
        print(f"  Saldo pendiente: ${factura.obtener_saldo_pendiente()}")
        print(f"  Detalles:")
        for detalle in factura.detalles:
            print(f"    {detalle}")
    
    print(f"\nReporte de ventas:")
    reporte = sistema.generar_reporte_ventas()
    for clave, valor in reporte.items():
        print(f"- {clave}: {valor}")
    
    print(f"\nFacturas pendientes: {len(sistema.obtener_facturas_pendientes())}")
    print(f"Facturas vencidas: {len(sistema.obtener_facturas_vencidas())}")
    
    # Exportar datos
    print(f"\n=== EXPORTACIÓN DE DATOS ===")
    datos_json = sistema.exportar_datos()
    print("Datos exportados (primeros 500 caracteres):")
    print(datos_json[:500] + "...")


if __name__ == "__main__":
    ejemplo_uso_sistema()
