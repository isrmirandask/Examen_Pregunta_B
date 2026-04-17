print("Evaluación N°1 Programación y Redes Virtualizadas")
print("Integrantes: Israel Miranda Piñones - Esteban Riquelme Rodriguez")
print("-" * 30)
nombre = input("Nombre: ")
apellido = input("Apellido: ")
seccion = input("Sección: ")
sede = input("Sede: ")
print(f"\nDatos: {nombre} {apellido} | Sección: {seccion} | Sede: {sede}")
print("-" * 30)
acl = int(input("Ingrese el número de ACL IPv4: "))
if 1 <= acl <= 99 or 1300 <= acl <= 1999:
    print(f"La ACL {acl} es una ACL Estándar.")
elif 100 <= acl <= 199 or 2000 <= acl <= 2699:
    print(f"La ACL {acl} es una ACL Extendida.")
else:
    print("El número no corresponde a una ACL válida.")
