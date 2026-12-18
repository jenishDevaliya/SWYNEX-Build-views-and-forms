
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q, Sum
from .models import InventoryRecord
from .forms import InventoryRecordForm


def inventory_list(request):
    records = InventoryRecord.objects.all()

    search = request.GET.get("search", "").strip()
    warehouse = request.GET.get("warehouse", "").strip()

    if search:
        records = records.filter(
            Q(sku__icontains=search) |
            Q(name__icontains=search)
        )

    if warehouse:
        records = records.filter(warehouse=warehouse)

    warehouses = (
        InventoryRecord.objects
        .values_list("warehouse", flat=True)
        .distinct()
        .order_by("warehouse")
    )

    total_records = InventoryRecord.objects.count()
    total_quantity = InventoryRecord.objects.aggregate(
        total=Sum("quantity")
    )["total"] or 0

    context = {
        "records": records,
        "search": search,
        "selected_warehouse": warehouse,
        "warehouses": warehouses,
        "total_records": total_records,
        "total_quantity": total_quantity,
    }

    return render(request, "inventory/inventory_list.html", context)


def inventory_add(request):
    if request.method == "POST":
        form = InventoryRecordForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Inventory record added successfully.")
            return redirect("inventory_list")
    else:
        form = InventoryRecordForm()

    return render(
        request,
        "inventory/inventory_form.html",
        {"form": form, "title": "Add Inventory"}
    )


def inventory_edit(request, pk):
    record = get_object_or_404(InventoryRecord, pk=pk)

    if request.method == "POST":
        form = InventoryRecordForm(request.POST, instance=record)

        if form.is_valid():
            form.save()
            messages.success(request, "Inventory updated successfully.")
            return redirect("inventory_list")
    else:
        form = InventoryRecordForm(instance=record)

    return render(
        request,
        "inventory/inventory_form.html",
        {"form": form, "title": "Edit Inventory"}
    )


def inventory_delete(request, pk):
    record = get_object_or_404(InventoryRecord, pk=pk)

    if request.method == "POST":
        record.delete()
        messages.success(request, "Inventory deleted successfully.")
        return redirect("inventory_list")

    return render(
        request,
        "inventory/inventory_confirm_delete.html",
        {"record": record}
    )
