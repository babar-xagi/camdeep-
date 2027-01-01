<script lang="ts">
	import { register } from '#lib/auth';

	let username = $state('');
	let email = $state('');
	let first_name = $state('');
	let last_name = $state('');
	let password = $state('');
	let error = $state('');

	async function submit(event: Event) {
		event.preventDefault();
		error = '';
		try {
			await register({ username, email, first_name, last_name, password, role: 'student' });
			window.location.href = '/profile';
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to register.';
		}
	}
</script>

<section class="page page-auth">
	<p class="eyebrow">Join</p>
	<h1 class="mt-4 text-5xl">Create an account</h1>
	<form class="card mt-8 space-y-4 p-6" onsubmit={submit}>
		<input class="field" placeholder="Username" bind:value={username} required />
		<input class="field" placeholder="Email" type="email" bind:value={email} required />
		<input class="field" placeholder="First name" bind:value={first_name} />
		<input class="field" placeholder="Last name" bind:value={last_name} />
		<input class="field" placeholder="Password" type="password" bind:value={password} required />
		<button class="btn btn-primary w-full">Join CAMDEEP</button>
		{#if error}<p class="text-red-700">{error}</p>{/if}
	</form>
</section>
