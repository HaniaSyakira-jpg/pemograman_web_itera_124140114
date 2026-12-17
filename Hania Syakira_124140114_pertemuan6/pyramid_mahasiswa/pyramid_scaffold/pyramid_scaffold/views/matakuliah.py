
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest

from pyramid_scaffold.models import Matakuliah


def valid_positive_integer(value):
    return (
        isinstance(value, int)
        and not isinstance(value, bool)
        and value > 0
    )


@view_config(
    route_name='matakuliah_list',
    request_method='GET',
    renderer='json'
)
def matakuliah_list(request):
    data = request.dbsession.query(Matakuliah).order_by(
        Matakuliah.id
    ).all()

    return {
        'success': True,
        'matakuliah': [item.to_dict() for item in data]
    }


@view_config(
    route_name='matakuliah_detail',
    request_method='GET',
    renderer='json'
)
def matakuliah_detail(request):
    item = request.dbsession.query(Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if item is None:
        request.response.status = 404
        return {
            'error': 'Matakuliah tidak ditemukan'
        }

    return {
        'success': True,
        'matakuliah': item.to_dict()
    }


@view_config(
    route_name='matakuliah_add',
    request_method='POST',
    renderer='json'
)
def matakuliah_add(request):
    try:
        data = request.json_body
    except Exception:
        raise HTTPBadRequest(json_body={
            'error': 'Format JSON tidak valid'
        })

    required_fields = ['kode_mk', 'nama_mk', 'sks', 'semester']

    for field in required_fields:
        if field not in data or data[field] is None or data[field] == '':
            raise HTTPBadRequest(json_body={
                'error': f'Field {field} wajib diisi!'
            })

    if not isinstance(data['kode_mk'], str) or not data['kode_mk'].strip():
        raise HTTPBadRequest(json_body={
            'error': 'kode_mk harus berupa teks'
        })

    if not isinstance(data['nama_mk'], str) or not data['nama_mk'].strip():
        raise HTTPBadRequest(json_body={
            'error': 'nama_mk harus berupa teks'
        })

    if not valid_positive_integer(data['sks']):
        raise HTTPBadRequest(json_body={
            'error': 'SKS harus berupa bilangan bulat positif'
        })

    if not valid_positive_integer(data['semester']):
        raise HTTPBadRequest(json_body={
            'error': 'Semester harus berupa bilangan bulat positif'
        })

    kode = data['kode_mk'].strip()

    existing = request.dbsession.query(Matakuliah).filter_by(
        kode_mk=kode
    ).first()

    if existing:
        raise HTTPBadRequest(json_body={
            'error': 'Kode mata kuliah sudah digunakan'
        })

    item = Matakuliah(
        kode_mk=kode,
        nama_mk=data['nama_mk'].strip(),
        sks=data['sks'],
        semester=data['semester']
    )

    request.dbsession.add(item)
    request.dbsession.flush()

    return {
        'success': True,
        'message': 'Matakuliah berhasil ditambahkan',
        'matakuliah': item.to_dict()
    }


@view_config(
    route_name='matakuliah_update',
    request_method='PUT',
    renderer='json'
)
def matakuliah_update(request):
    item = request.dbsession.query(Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if item is None:
        request.response.status = 404
        return {
            'error': 'Matakuliah tidak ditemukan'
        }

    try:
        data = request.json_body
    except Exception:
        raise HTTPBadRequest(json_body={
            'error': 'Format JSON tidak valid'
        })

    if not isinstance(data, dict) or not data:
        raise HTTPBadRequest(json_body={
            'error': 'Data pembaruan tidak boleh kosong'
        })

    if 'kode_mk' in data:
        if not isinstance(data['kode_mk'], str) or not data['kode_mk'].strip():
            raise HTTPBadRequest(json_body={
                'error': 'kode_mk harus berupa teks'
            })

        kode = data['kode_mk'].strip()

        duplicate = request.dbsession.query(Matakuliah).filter(
            Matakuliah.kode_mk == kode,
            Matakuliah.id != item.id
        ).first()

        if duplicate:
            raise HTTPBadRequest(json_body={
                'error': 'Kode mata kuliah sudah digunakan'
            })

        item.kode_mk = kode

    if 'nama_mk' in data:
        if not isinstance(data['nama_mk'], str) or not data['nama_mk'].strip():
            raise HTTPBadRequest(json_body={
                'error': 'nama_mk harus berupa teks'
            })

        item.nama_mk = data['nama_mk'].strip()

    if 'sks' in data:
        if not valid_positive_integer(data['sks']):
            raise HTTPBadRequest(json_body={
                'error': 'SKS harus berupa bilangan bulat positif'
            })

        item.sks = data['sks']

    if 'semester' in data:
        if not valid_positive_integer(data['semester']):
            raise HTTPBadRequest(json_body={
                'error': 'Semester harus berupa bilangan bulat positif'
            })

        item.semester = data['semester']

    request.dbsession.flush()

    return {
        'success': True,
        'message': 'Matakuliah berhasil diperbarui',
        'matakuliah': item.to_dict()
    }


@view_config(
    route_name='matakuliah_delete',
    request_method='DELETE',
    renderer='json'
)
def matakuliah_delete(request):
    item = request.dbsession.query(Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if item is None:
        request.response.status = 404
        return {
            'error': 'Matakuliah tidak ditemukan'
        }

    request.dbsession.delete(item)

    return {
        'success': True,
        'message': 'Matakuliah berhasil dihapus'
    }
