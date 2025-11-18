from src.models.sicar_model import SicarModel

def debug_busqueda():
    model = SicarModel()
    
    print("🔍 DEBUG: Probando base de datos...")
    
    # 1. Ver todos los tickets disponibles
    print("\n📋 Todos los tickets en la base de datos:")
    try:
        todos_tickets = model.obtener_todos_tickets()
        print(f"✅ Se encontraron {len(todos_tickets)} tickets")
        
        for i, ticket in enumerate(todos_tickets[:5]):  # Mostrar primeros 5
            print(f"   {i+1}. NumTicket: {ticket.get('NumTicketSicar', 'N/A')}, "
                  f"Cliente: {ticket.get('NombreCliente', 'N/A')}, "
                  f"Fecha: {ticket.get('FechaRecepcion', 'N/A')}")
    
    except Exception as e:
        print(f"❌ Error obteniendo todos los tickets: {e}")
        return
    
    # 2. Probar búsqueda específica
    if todos_tickets:
        primer_ticket_num = todos_tickets[0]['NumTicketSicar']
        print(f"\n🔎 Probando búsqueda del ticket {primer_ticket_num}:")
        
        try:
            resultado = model.obtener_ticket_por_numero(primer_ticket_num)
            print(f"✅ Resultado de la búsqueda: {resultado}")
            
            if resultado and len(resultado) > 0:
                ticket_encontrado = resultado[0]
                print(f"✅ Ticket encontrado:")
                print(f"   - NumTicketSicar: {ticket_encontrado.get('NumTicketSicar', 'N/A')}")
                print(f"   - NombreCliente: {ticket_encontrado.get('NombreCliente', 'N/A')}")
                print(f"   - FechaRecepcion: {ticket_encontrado.get('FechaRecepcion', 'N/A')}")
                print(f"   - IdCliente: {ticket_encontrado.get('IdCliente', 'N/A')}")
            else:
                print("❌ No se encontró el ticket")
                
        except Exception as e:
            print(f"❌ Error en búsqueda específica: {e}")
    
    # 3. Probar con un número conocido
    print(f"\n🎯 Probando con ticket 1001:")
    try:
        resultado_1001 = model.obtener_ticket_por_numero(1001)
        print(f"✅ Resultado para ticket 1001: {resultado_1001}")
        if resultado_1001 and len(resultado_1001) > 0:
            ticket_1001 = resultado_1001[0]
            print(f"   - Cliente: {ticket_1001.get('NombreCliente', 'N/A')}")
            print(f"   - Fecha: {ticket_1001.get('FechaRecepcion', 'N/A')}")
    except Exception as e:
        print(f"❌ Error con ticket 1001: {e}")

if __name__ == "__main__":
    debug_busqueda()
    input("\nPresiona Enter para salir...")