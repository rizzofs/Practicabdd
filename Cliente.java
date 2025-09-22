import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.stream.Collectors;

/**
 * =====================================================
 * EJEMPLO: CLASE CLIENTE - ENFOQUE ORIENTADO A OBJETOS EN JAVA
 * =====================================================
 * Esta clase representa un cliente en el sistema de facturación
 * con todas sus propiedades y comportamientos encapsulados
 */

public class Cliente {
    
    // =====================================================
    // ENUMS INTERNOS
    // =====================================================
    
    public enum TipoDireccion {
        FACTURACION("FACTURACION"),
        ENVIO("ENVIO"),
        PRINCIPAL("PRINCIPAL");
        
        private final String valor;
        
        TipoDireccion(String valor) {
            this.valor = valor;
        }
        
        public String getValor() {
            return valor;
        }
    }
    
    // =====================================================
    // CLASE INTERNA DIRECCION
    // =====================================================
    
    public static class Direccion {
        private String calle;
        private String numero;
        private String ciudad;
        private String codigoPostal;
        private String provincia;
        private TipoDireccion tipo;
        private String pais;
        private boolean activa;
        
        // Constructor
        public Direccion(String calle, String numero, String ciudad, String codigoPostal, 
                        String provincia, TipoDireccion tipo, String pais) {
            this.calle = calle;
            this.numero = numero;
            this.ciudad = ciudad;
            this.codigoPostal = codigoPostal;
            this.provincia = provincia;
            this.tipo = tipo;
            this.pais = pais;
            this.activa = true;
        }
        
        // Constructor con valores por defecto
        public Direccion(String calle, String numero, String ciudad, String codigoPostal, 
                        String provincia) {
            this(calle, numero, ciudad, codigoPostal, provincia, TipoDireccion.PRINCIPAL, "Argentina");
        }
        
        // Getters y Setters
        public String getCalle() { return calle; }
        public void setCalle(String calle) { this.calle = calle; }
        
        public String getNumero() { return numero; }
        public void setNumero(String numero) { this.numero = numero; }
        
        public String getCiudad() { return ciudad; }
        public void setCiudad(String ciudad) { this.ciudad = ciudad; }
        
        public String getCodigoPostal() { return codigoPostal; }
        public void setCodigoPostal(String codigoPostal) { this.codigoPostal = codigoPostal; }
        
        public String getProvincia() { return provincia; }
        public void setProvincia(String provincia) { this.provincia = provincia; }
        
        public TipoDireccion getTipo() { return tipo; }
        public void setTipo(TipoDireccion tipo) { this.tipo = tipo; }
        
        public String getPais() { return pais; }
        public void setPais(String pais) { this.pais = pais; }
        
        public boolean isActiva() { return activa; }
        public void setActiva(boolean activa) { this.activa = activa; }
        
        @Override
        public String toString() {
            return String.format("%s %s, %s, %s", calle, numero, ciudad, provincia);
        }
        
        @Override
        public boolean equals(Object obj) {
            if (this == obj) return true;
            if (obj == null || getClass() != obj.getClass()) return false;
            Direccion direccion = (Direccion) obj;
            return Objects.equals(calle, direccion.calle) &&
                   Objects.equals(numero, direccion.numero) &&
                   Objects.equals(ciudad, direccion.ciudad) &&
                   Objects.equals(codigoPostal, direccion.codigoPostal);
        }
        
        @Override
        public int hashCode() {
            return Objects.hash(calle, numero, ciudad, codigoPostal);
        }
    }
    
    // =====================================================
    // ATRIBUTOS DE LA CLASE CLIENTE
    // =====================================================
    
    private Integer idCliente;
    private String nombre;
    private String apellido;
    private String email;
    private String telefono;
    private LocalDate fechaRegistro;
    private boolean activo;
    private List<Direccion> direcciones;
    private List<Factura> facturas;
    
    // =====================================================
    // CONSTRUCTORES
    // =====================================================
    
    /**
     * Constructor principal
     */
    public Cliente(String nombre, String apellido, String email, String telefono) {
        this.nombre = nombre;
        this.apellido = apellido;
        this.email = email;
        this.telefono = telefono;
        this.fechaRegistro = LocalDate.now();
        this.activo = true;
        this.direcciones = new ArrayList<>();
        this.facturas = new ArrayList<>();
    }
    
    /**
     * Constructor con ID (para casos donde ya existe en BD)
     */
    public Cliente(Integer idCliente, String nombre, String apellido, String email, String telefono) {
        this(nombre, apellido, email, telefono);
        this.idCliente = idCliente;
    }
    
    // =====================================================
    // GETTERS Y SETTERS
    // =====================================================
    
    public Integer getIdCliente() { return idCliente; }
    public void setIdCliente(Integer idCliente) { this.idCliente = idCliente; }
    
    public String getNombre() { return nombre; }
    public void setNombre(String nombre) { this.nombre = nombre; }
    
    public String getApellido() { return apellido; }
    public void setApellido(String apellido) { this.apellido = apellido; }
    
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    
    public String getTelefono() { return telefono; }
    public void setTelefono(String telefono) { this.telefono = telefono; }
    
    public LocalDate getFechaRegistro() { return fechaRegistro; }
    public void setFechaRegistro(LocalDate fechaRegistro) { this.fechaRegistro = fechaRegistro; }
    
    public boolean isActivo() { return activo; }
    public void setActivo(boolean activo) { this.activo = activo; }
    
    public List<Direccion> getDirecciones() { return new ArrayList<>(direcciones); }
    public void setDirecciones(List<Direccion> direcciones) { this.direcciones = new ArrayList<>(direcciones); }
    
    public List<Factura> getFacturas() { return new ArrayList<>(facturas); }
    public void setFacturas(List<Factura> facturas) { this.facturas = new ArrayList<>(facturas); }
    
    // =====================================================
    // MÉTODOS DE NEGOCIO
    // =====================================================
    
    /**
     * Agrega una dirección al cliente
     */
    public void agregarDireccion(Direccion direccion) {
        if (direccion != null) {
            this.direcciones.add(direccion);
        }
    }
    
    /**
     * Obtiene la dirección principal del cliente
     */
    public Direccion obtenerDireccionPrincipal() {
        return direcciones.stream()
                .filter(dir -> dir.getTipo() == TipoDireccion.PRINCIPAL && dir.isActiva())
                .findFirst()
                .orElse(null);
    }
    
    /**
     * Obtiene todas las direcciones activas
     */
    public List<Direccion> obtenerDireccionesActivas() {
        return direcciones.stream()
                .filter(Direccion::isActiva)
                .collect(Collectors.toList());
    }
    
    /**
     * Desactiva una dirección específica
     */
    public boolean desactivarDireccion(Direccion direccion) {
        if (direcciones.contains(direccion)) {
            direccion.setActiva(false);
            return true;
        }
        return false;
    }
    
    /**
     * Agrega una factura al cliente
     */
    public void agregarFactura(Factura factura) {
        if (factura != null && !facturas.contains(factura)) {
            this.facturas.add(factura);
        }
    }
    
    /**
     * Calcula el total de compras del cliente
     */
    public double calcularTotalCompras() {
        return facturas.stream()
                .filter(factura -> factura.getEstado() != Factura.EstadoFactura.CANCELADA)
                .mapToDouble(Factura::getTotal)
                .sum();
    }
    
    /**
     * Obtiene el número total de facturas
     */
    public int obtenerCantidadFacturas() {
        return facturas.size();
    }
    
    /**
     * Obtiene facturas por estado
     */
    public List<Factura> obtenerFacturasPorEstado(Factura.EstadoFactura estado) {
        return facturas.stream()
                .filter(factura -> factura.getEstado() == estado)
                .collect(Collectors.toList());
    }
    
    /**
     * Obtiene facturas pendientes de pago
     */
    public List<Factura> obtenerFacturasPendientes() {
        return obtenerFacturasPorEstado(Factura.EstadoFactura.PENDIENTE);
    }
    
    /**
     * Obtiene facturas pagadas
     */
    public List<Factura> obtenerFacturasPagadas() {
        return obtenerFacturasPorEstado(Factura.EstadoFactura.PAGADA);
    }
    
    /**
     * Calcula el promedio de facturas
     */
    public double calcularPromedioFacturas() {
        if (facturas.isEmpty()) {
            return 0.0;
        }
        return calcularTotalCompras() / facturas.size();
    }
    
    /**
     * Verifica si el cliente tiene facturas vencidas
     */
    public boolean tieneFacturasVencidas() {
        return facturas.stream()
                .anyMatch(Factura::estaVencida);
    }
    
    /**
     * Obtiene el nombre completo del cliente
     */
    public String obtenerNombreCompleto() {
        return String.format("%s %s", nombre, apellido);
    }
    
    /**
     * Valida si el email tiene formato correcto
     */
    public boolean esEmailValido() {
        if (email == null || email.trim().isEmpty()) {
            return false;
        }
        return email.matches("^[A-Za-z0-9+_.-]+@(.+)$");
    }
    
    /**
     * Valida si el teléfono tiene formato correcto
     */
    public boolean esTelefonoValido() {
        if (telefono == null || telefono.trim().isEmpty()) {
            return false;
        }
        // Formato argentino: 11-1234-5678 o 11 1234 5678
        return telefono.matches("^\\d{2}[-\\s]?\\d{4}[-\\s]?\\d{4}$");
    }
    
    /**
     * Valida todos los datos del cliente
     */
    public List<String> validarDatos() {
        List<String> errores = new ArrayList<>();
        
        if (nombre == null || nombre.trim().isEmpty()) {
            errores.add("El nombre es obligatorio");
        }
        
        if (apellido == null || apellido.trim().isEmpty()) {
            errores.add("El apellido es obligatorio");
        }
        
        if (!esEmailValido()) {
            errores.add("El email no tiene un formato válido");
        }
        
        if (telefono != null && !telefono.trim().isEmpty() && !esTelefonoValido()) {
            errores.add("El teléfono no tiene un formato válido");
        }
        
        return errores;
    }
    
    /**
     * Verifica si el cliente está completo (tiene datos mínimos)
     */
    public boolean estaCompleto() {
        return validarDatos().isEmpty() && !direcciones.isEmpty();
    }
    
    // =====================================================
    // MÉTODOS DE UTILIDAD
    // =====================================================
    
    @Override
    public String toString() {
        return String.format("%s (%s)", obtenerNombreCompleto(), email);
    }
    
    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (obj == null || getClass() != obj.getClass()) return false;
        Cliente cliente = (Cliente) obj;
        return Objects.equals(email, cliente.email);
    }
    
    @Override
    public int hashCode() {
        return Objects.hash(email);
    }
    
    /**
     * Convierte el cliente a formato JSON (simplificado)
     */
    public String toJson() {
        StringBuilder json = new StringBuilder();
        json.append("{");
        json.append("\"idCliente\":").append(idCliente != null ? idCliente : "null").append(",");
        json.append("\"nombre\":\"").append(nombre).append("\",");
        json.append("\"apellido\":\"").append(apellido).append("\",");
        json.append("\"email\":\"").append(email).append("\",");
        json.append("\"telefono\":\"").append(telefono != null ? telefono : "").append("\",");
        json.append("\"fechaRegistro\":\"").append(fechaRegistro).append("\",");
        json.append("\"activo\":").append(activo).append(",");
        json.append("\"totalCompras\":").append(calcularTotalCompras()).append(",");
        json.append("\"cantidadFacturas\":").append(obtenerCantidadFacturas()).append(",");
        json.append("\"direcciones\":[");
        
        for (int i = 0; i < direcciones.size(); i++) {
            if (i > 0) json.append(",");
            Direccion dir = direcciones.get(i);
            json.append("{");
            json.append("\"calle\":\"").append(dir.getCalle()).append("\",");
            json.append("\"numero\":\"").append(dir.getNumero()).append("\",");
            json.append("\"ciudad\":\"").append(dir.getCiudad()).append("\",");
            json.append("\"codigoPostal\":\"").append(dir.getCodigoPostal()).append("\",");
            json.append("\"provincia\":\"").append(dir.getProvincia()).append("\",");
            json.append("\"tipo\":\"").append(dir.getTipo().getValor()).append("\",");
            json.append("\"pais\":\"").append(dir.getPais()).append("\",");
            json.append("\"activa\":").append(dir.isActiva());
            json.append("}");
        }
        
        json.append("]");
        json.append("}");
        return json.toString();
    }
    
    // =====================================================
    // MÉTODO MAIN PARA EJEMPLO DE USO
    // =====================================================
    
    public static void main(String[] args) {
        System.out.println("=== EJEMPLO DE USO - CLASE CLIENTE EN JAVA ===\n");
        
        // Crear cliente
        Cliente cliente = new Cliente("Juan", "Pérez", "juan.perez@email.com", "11-1234-5678");
        cliente.setIdCliente(1);
        
        // Agregar direcciones
        Direccion direccionPrincipal = new Direccion(
            "Av. Corrientes", "1234", "Buenos Aires", "1043", "CABA"
        );
        cliente.agregarDireccion(direccionPrincipal);
        
        Direccion direccionEnvio = new Direccion(
            "Calle Florida", "567", "Buenos Aires", "1005", "CABA", 
            TipoDireccion.ENVIO, "Argentina"
        );
        cliente.agregarDireccion(direccionEnvio);
        
        // Mostrar información del cliente
        System.out.println("Cliente creado: " + cliente);
        System.out.println("Nombre completo: " + cliente.obtenerNombreCompleto());
        System.out.println("Email válido: " + cliente.esEmailValido());
        System.out.println("Teléfono válido: " + cliente.esTelefonoValido());
        System.out.println("Cliente completo: " + cliente.estaCompleto());
        
        // Mostrar direcciones
        System.out.println("\nDirecciones:");
        for (Direccion dir : cliente.getDirecciones()) {
            System.out.println("- " + dir + " (" + dir.getTipo().getValor() + ")");
        }
        
        System.out.println("Dirección principal: " + cliente.obtenerDireccionPrincipal());
        
        // Mostrar estadísticas
        System.out.println("\nEstadísticas:");
        System.out.println("- Total compras: $" + cliente.calcularTotalCompras());
        System.out.println("- Cantidad facturas: " + cliente.obtenerCantidadFacturas());
        System.out.println("- Promedio facturas: $" + cliente.calcularPromedioFacturas());
        
        // Validar datos
        List<String> errores = cliente.validarDatos();
        if (errores.isEmpty()) {
            System.out.println("\n✓ Todos los datos del cliente son válidos");
        } else {
            System.out.println("\n✗ Errores encontrados:");
            for (String error : errores) {
                System.out.println("- " + error);
            }
        }
        
        // Exportar a JSON
        System.out.println("\n=== EXPORTACIÓN JSON ===");
        System.out.println(cliente.toJson());
    }
}
